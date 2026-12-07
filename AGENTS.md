# AGENTS.md

Rules for any agent working in this repository (the `cb-skills` package).

## Versioning

- Versions use semver without the `v` prefix (for example `0.1.0`); a new skill starts at `0.1.0` in `skills/index.json`.
- Bumps exist only to refresh the HTTP catalog cache after a skill has already been distributed; a change made before any distribution does not need one. No bump is needed for repository docs, files unrelated to the catalog, or edits to skills that were never distributed.
- For each task, review the diff against the distributed catalog payload: each skill's `SKILL.md`, its listed `references/` and other resources, and the `files` list in `index.json`. If a distributed entry changed, report the affected skill(s), the proposed new catalog version(s), and why the cache needs a refresh — then ask the user for explicit approval before editing any version. Never bump on your own initiative.
- Do not add per-file versions: neither the Agent Skills format nor the Markdown agent files requires one for loading.

## Git

- Never run `git commit`, `git push`, or any other command that changes repository history. The user makes all commits.
- End implementation tasks with one suggested commit message for the user.
- Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/): `type(scope): description`, with the scope optional (for example `docs: clarify manual installation`).
- You may use read-only git commands (status, log, diff) to understand the state of the repository.

## Skills

- Skills are written in English, for any user: no personal paths, vaults, agents, or configurations inside skill files.
- Each skill follows the shared pattern: a `SKILL.md` with the loop contract and a `references/` folder anchored to primary sources.
- When adding a skill, update `skills/index.json` (with the user's version approval) and the tree in `README.md`.
