---
name: codex-chat-handoff
description: Use at a turn boundary in an active Codex desktop local project chat when context compaction or other concrete context pressure threatens task continuity, or when the user explicitly requests a handoff or a read-only handoff test. Do not use for completed tasks or projectless chats.
---

# Codex chat handoff

The user has authorized automatic handoffs for ongoing local Codex project work. This skill runs only while an agent is already active in a chat. It cannot monitor idle chats or read an exact remaining-context value.

## Decide whether to hand off

At a safe turn boundary, hand off when there is an unfinished objective and concrete context pressure: a compaction summary appeared, earlier task-critical decisions are no longer reliably available, or the current long context is already causing material continuity errors. The user may also request an immediate handoff or a read-only handoff test; honor that request even in a short chat. Do not create a chat just because a fixed number of turns elapsed. A fresh destination chat must not hand off again on its first turn; assess only after new work has added context pressure. If the current task is finished, answer in this chat.

## Identify the destination

Use `mcp__codex_app__list_projects` to find the single saved **local Codex** project whose path equals the current project checkout. Use that exact `projectId` with `environment: {"type":"local"}`. Do not use `fork_thread`, because that carries the old history. Do not hand off a projectless chat, ChatGPT project, remote thread, or a Codex worktree chat when the local project checkout would differ from the current worktree. If the source project cannot be matched uniquely, stay in the current chat and explain the limitation.

## Prepare the continuation prompt

Write a concise, self-contained prompt that another agent can execute immediately. Include:

- The user's active goal and the next concrete action.
- Decisions, constraints, authorization, and success criteria that still matter.
- Completed work with evidence, including relevant absolute file paths and test results.
- Current blockers or uncertainties, and what to verify next.
- A unique handoff marker in both the prompt and the new chat title.

Separate verified facts from assumptions. Do not copy the full transcript, secrets, credentials, or irrelevant tool output. State that this is a fresh chat created under the user's standing authorization and that the destination agent should continue the task without asking for a new go-ahead. If a Codex Goal exists, convey its objective and status as text; do not claim the Goal object itself transferred.

