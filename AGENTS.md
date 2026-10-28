# AGENTS.md

Rules for any agent working in this repository (the `cb-skills` package).

## Versioning

- Versions use semver without the `v` prefix (for example `0.1.0`); a new skill starts at `0.1.0`.
- Never bump a skill's `version` in `skills/index.json` on your own initiative.
- Before bumping any version, ask the user and wait for an explicit yes.
- Bumps exist only to refresh the HTTP catalog cache after a skill has already been distributed; a change made before any distribution does not need one.

## Git

- Never run `git commit`, `git push`, or any other command that changes repository history. The user makes all commits.
- You may use read-only git commands (status, log, diff) to understand the state of the repository.

## Skills

- Skills are written in English, for any user: no personal paths, vaults, agents, or configurations inside skill files.
- Each skill follows the shared pattern: a `SKILL.md` with the loop contract and a `references/` folder anchored to primary sources.
- When adding a skill, update `skills/index.json` (with the user's version approval) and the tree in `README.md`.
