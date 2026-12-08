# Example continuation prompt

This is a fresh chat created under the user's standing authorization for a Codex project handoff. Marker: sample-project-20261207-001.

Active goal: finish the project's export command and verify the generated file.

Decisions and constraints: preserve the existing CLI interface; work in the same saved local project; do not publish or delete existing files.

Verified state: the parser was updated in /absolute/path/to/project/src/cli.py. The focused parser tests passed. The export test has not run yet.

Next action: run the focused export test, fix any failure, then report the result. Continue without asking for a new go-ahead. Do not hand off again on this first turn.
