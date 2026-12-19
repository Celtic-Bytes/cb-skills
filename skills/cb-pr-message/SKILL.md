---
name: cb-pr-message
description: Write a clear, concise pull request title and body from the changes on the current branch. Gathers the diff against the base branch with git, summarizes what changed and why for the reviewer, and iterates on the draft. Use when the user asks to write or summarize a PR message, create a pull request description, or generate text for a merge request.
license: MIT
compatibility: Portable Agent Skills format for VS Code/Copilot, OpenCode, and other clients that support SKILL.md. Requires git in a repository with a base branch to compare against; the gh CLI or any PR host is used only when available.
metadata:
  workflow: gather-draft-refine-loop
  domain: pull-requests
---

# PR Message

Iterate toward a pull request title and body the user approves until one of these terminal conditions is reached:

- The user confirms the message is good.
- The user explicitly cancels or changes the task.
- The current harness enforces a hard tool, time, context, or step limit; when that happens, report the exact loop state and the next action needed.

## Loop Contract

The loop always has exactly three phases, in this order:

1. Gather
2. Draft
3. Refine

Enter each phase only after the previous one is complete. When the user requests changes to the draft, refine the existing draft with the feedback; do not restart the gathering unless the user points to changes that were missed.

Maintain a concise loop state in the conversation or available memory:

- Branch and base: the current branch and the branch it is compared against.
- Change map: the grouped summary of what changed and how it was verified.
- Draft: the current title and body, refined across passes.
- Current phase: Gather, Draft, or Refine.

## Phase 1: Gather

1. Detect the current branch and the base branch. When the base is obvious (the repository default, or a conventional name the user named), use it without asking. When it is genuinely ambiguous, ask one question.
2. Run the git commands from `references/git-commands.md` to build the change map: the commits in the branch, the file-level statistics, and the classification of each file (code, tests, docs, config, generated or lockfile).
3. Read the diff of the files that matter — the code and config that carries the change. Skip generated files, lockfiles, and pure formatting changes; when the skipped part is a meaningful share of the diff, say so in one line.
4. Look for verification evidence: tests that run against the change, CI status, or a runnable check. Record what exists; do not assume what does not.
5. Note anything the reviewer must know that the diff does not say: breaking changes, migrations, new configuration, or behavior that depends on another PR.

A pass is complete only when you can state the branch and base, the grouped change map, and the verification evidence (or its absence).

## Phase 2: Draft

Write the title and body following `references/pr-structure.md`. The non-negotiables:

1. One title: a single sentence in imperative or noun form, at most about 70 characters, that states what the PR does.
2. Structure the body for a reviewer who has thirty seconds: a short What, grouped How bullets, Verified, and Notes only when something applies.
3. Group the How by functional area, never by file; a reviewer needs to know what changed and why, not to audit a file list.
4. Leave out the small details: renaming a variable, adjusting an import, or formatting a block belongs nowhere unless it changes behavior.
5. Write in English by default; switch to another language only when the user asks for it.
6. Report verification exactly as it was: name the tests or checks that ran and their result; when nothing ran, say so plainly instead of implying coverage.
7. Use a Mermaid diagram only when it visibly clarifies a change a paragraph cannot say — for example a new flow between services or a state change; never as decoration.
8. Never include secrets, tokens, credentials, or personal data found in the diff; if one is present, flag it to the user and leave it out of the message.

## Phase 3: Refine

1. Show the full draft — title and body — and ask how the user wants to proceed: ship it as-is, adjust something, or save it.
2. When the user asks for adjustments, refine the same draft and show it again.
3. When the gh CLI is available and the user asks, offer `gh pr create` with the prepared title and body; run it only after explicit confirmation, never automatically.
4. When the user wants the text stored, write it to the file they name, or propose a sensible default (for example `pr-message.md` in the working directory) and confirm before writing.
5. When the user confirms the message is done, stop the loop with a one-line recap of what the message covers.

## Reliability Rules

- The message describes the branch as it is: every claim in it traces to a commit, a diff, or a check that actually ran.
- Keep the length a reviewer can read in one sitting; when the change is large, summarize the areas and point to the most important file or commit instead of listing everything.
- Keep the scope on the branch under review; do not pull in changes from other branches or uncommitted work unless the user says to.
- When git commands cannot be run (no repository, no base branch, detached state without a reference), say which one and what was used instead.

## Portable Harness Notes

Map each phase to the tools the current harness exposes (terminal, file read, search). The required behavior is the loop, not a specific tool name. When the terminal is unavailable, ask the user for the change summary or diff and draft from that, clearly flagged as user-supplied.
