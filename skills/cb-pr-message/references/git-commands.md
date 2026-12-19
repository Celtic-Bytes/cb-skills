# Git Commands — Gathering the Change Map

The exact commands to build the change map in Phase 1. Run them from the repository root, on the branch under review.

## Current Branch and Base

```bash
git branch --show-current          # the branch under review
git remote show origin | grep "HEAD branch"   # the remote default branch, when a remote exists
```

Use the repository default branch as the base when it is known; common conventions are `main`, `master`, or `develop`. When a PR already exists for the branch, its base is authoritative. Ask only when none of these is obvious.

With the gh CLI:

```bash
gh repo view --json defaultBranchRef --jq .defaultBranchRef.name
```

## Merge Base

The point where the branch diverged from the base; every range below is measured from it:

```bash
git merge-base HEAD <base>
```

When the command fails (unrelated histories, no common ancestor), say so and fall back to the commits that exist on the branch but not on the base:

```bash
git log --oneline <base>..HEAD
```

## What Changed

```bash
git log --oneline <merge-base>..HEAD          # the commits, newest last
git diff --stat <merge-base>..HEAD            # files and line counts
git diff --name-status <merge-base>..HEAD     # status per file: A added, M modified, D deleted, R renamed
```

Classify each file before reading it:

- **Code**: carries the change; read its diff.
- **Tests**: verification evidence; note what they cover.
- **Docs**: mention in one line only when the doc change is part of the point.
- **Config**: always mention; configuration is what reviewers miss.
- **Generated / lockfiles / formatting**: skip; note in one line when they are a meaningful share of the diff.

## Reading the Diffs

```bash
git diff <merge-base>..HEAD -- <path>         # one file at a time, for the files that matter
```

Read code and config first. When the diff is large, read the files with the biggest behavioral change and summarize the rest from the name-status.

## Verification Evidence

- Tests: run the project's test command for the affected area when it exists, or note that the branch's CI ran the suite.
- CI: `gh pr view <number> --json statusCheckRollup` when a PR already exists; otherwise note that CI has not run on the branch yet.
- Manual checks: record what the user says they did; do not invent them.

## Edge Cases

- **No commits ahead of the base**: the branch is empty relative to the base; say so and ask what to compare.
- **Detached HEAD**: use the commit hash as the branch reference and name it in the message.
- **Uncommitted work**: it is not part of the branch; mention it separately if the user wants it in scope, otherwise leave it out.
- **No git at all**: ask the user for a summary or a diff and draft from that, flagged as user-supplied.
