# ThreadRelay

A private Codex skill that carries active project work into a fresh chat when context gets crowded.

The source package is skills-only. Its portable plugin identity remains codex-context-handoff so the installed private plugin can be updated without creating a duplicate.

## Setup

Install the private plugin package. Add the section in global-agents-section.md to your global Codex AGENTS.md. The current owner has already done both. New chats load the global instruction and can find the skill.

The plugin contains plugin.json and skills/codex-chat-handoff/SKILL.md. Run python3 scripts/package.py to build an update archive after editing.
