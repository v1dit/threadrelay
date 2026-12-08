#!/usr/bin/env python3
from __future__ import annotations
import json
import zipfile
from pathlib import Path
from validate import validate

ROOT = Path(__file__).resolve().parents[1]
FILES = ("plugin.json", "skills/codex-chat-handoff/SKILL.md")

def package(root: Path = ROOT) -> Path:
    problems = validate(root)
    if problems:
        raise ValueError("; ".join(problems))
    manifest = json.loads((root / "plugin.json").read_text())
    output = root / "dist" / f"threadrelay-{manifest['version']}.zip"
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for rel in FILES:
            info = zipfile.ZipInfo(f"codex-context-handoff/{rel}", (1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, (root / rel).read_bytes())
    return output

if __name__ == "__main__":
    print(package())
