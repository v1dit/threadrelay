# Acceptance checks

1. A short fresh chat without context pressure stays in place.
2. An explicit read-only test handoff creates exactly one destination in the same saved local project.
3. The destination receives the essentials and completes the next action without a second message.
4. Reusing an existing handoff marker discovers the destination and creates no duplicate.
5. An uncertain create result never triggers an automatic retry with a new marker.
6. Projectless, remote, and mismatched worktree chats stay in the source with an explanation.

The first four checks were exercised in a saved local test project on December 7, 2026. The fifth and sixth are procedural guards in the skill and require a controlled fault or worktree fixture to exercise live.
