#!/usr/bin/env python3
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
NAME = "codex-context-handoff"
SKILL = "codex-chat-handoff"

def validate(root: Path) -> list[str]:
    errors: list[str] = []
    try:
        manifest = json.loads((root / "plugin.json").read_text())
    except (OSError, json.JSONDecodeError) as exc:
        return [f"plugin.json: {exc}"]
    if manifest.get("$schema") != SCHEMA:
        errors.append("plugin.json: unsupported schema")
    if manifest.get("name") != NAME:
        errors.append("plugin.json: wrong plugin name")
    if not re.fullmatch(r"\d+\.\d+\.\d+", manifest.get("version", "")):
        errors.append("plugin.json: version must be SemVer")
    ui = manifest.get("extensions", {}).get("com.openai", {}).get("interface", {})
    if not ui.get("displayName"):
        errors.append("plugin.json: displayName is required")
    if not (1 <= len(ui.get("shortDescription", "")) <= 30):
        errors.append("plugin.json: shortDescription must be 1-30 characters")
    skill_path = root / "skills" / SKILL / "SKILL.md"
    try:
        skill = skill_path.read_text()
    except OSError as exc:
        errors.append(f"skill: {exc}")
        skill = ""
    frontmatter = re.match(r"\A---\n(.*?)\n---\n", skill, re.S)
    if not frontmatter:
        errors.append("skill: YAML frontmatter missing")
    else:
        fields = dict(re.findall(r"^(name|description):\s*(.+)$", frontmatter.group(1), re.M))
        if fields.get("name") != SKILL:
            errors.append("skill: wrong name")
        if not fields.get("description"):
            errors.append("skill: description is required")
    trigger = root / "global-agents-section.md"
    try:
        guidance = trigger.read_text()
    except OSError as exc:
        errors.append(f"global trigger: {exc}")
    else:
        if guidance.count("<!-- codex-context-handoff:start -->") != 1 or guidance.count("<!-- codex-context-handoff:end -->") != 1:
            errors.append("global trigger: expected one marked section")
        if SKILL not in guidance:
            errors.append("global trigger: skill name missing")
    return errors

if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    problems = validate(root)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        raise SystemExit(1)
    print("ThreadRelay package metadata valid")
