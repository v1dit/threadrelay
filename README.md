# ThreadRelay

A private Codex skill that carries active project work into a fresh chat when context gets crowded.

The source package is skills-only. Its portable plugin identity remains codex-context-handoff so the installed private plugin can be updated without creating a duplicate.

## Setup

Install the private plugin package. Add the section in global-agents-section.md to your global Codex AGENTS.md. The current owner has already done both. New chats load the global instruction and can find the skill.

The plugin contains plugin.json and skills/codex-chat-handoff/SKILL.md. Run python3 scripts/package.py to build an update archive after editing.

## Behavior

During an active turn, the agent checks for concrete context pressure. For an unfinished task in a saved local project, it prepares a brief with the goal, decisions, files, results, blockers, and next action. It then creates one fresh chat in that same project. The destination begins from the brief.

An explicit handoff request can also start this flow in a short chat. The source stays available for reference.

## Limits and verification

ThreadRelay checks only while Codex is active. A skill cannot watch idle chats or read an exact remaining-context meter. It currently supports saved local Codex project chats in the project's checkout. The global trigger is intentionally short; the skill contains the detailed procedure.

Run python3 scripts/validate.py and python3 -m unittest discover -s tests before packaging. The acceptance scenarios are in docs/acceptance.md.
