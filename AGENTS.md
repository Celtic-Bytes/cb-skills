# AGENTS.md

Rules for any agent working in this repository (the `cb-skills` package).

## Versioning

- Versions use semver without the `v` prefix (for example `0.1.0`); a new skill starts at `0.1.0` in `skills/index.json`.
- Bumps exist only to refresh the HTTP catalog cache after a skill has already been distributed; a change made before any distribution does not need one. No bump is needed for repository docs, files unrelated to the catalog, or edits to skills that were never distributed.
- For each task, check whether a distributed skill's payload changed: its `SKILL.md`, other files listed in `skills/index.json`, or the `files` list itself. Bump that skill's catalog version as part of the change, without asking for approval. If an unpublished bump already covers the change, keep it. Report which versions changed and why.
- Do not add per-file versions: neither the Agent Skills format nor the Markdown agent files requires one for loading.

## Git

- Never run `git commit`, `git push`, or any other command that changes repository history. The user makes all commits.
- End implementation tasks with one suggested commit message for the user.
- Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/): `type(scope): description`, with the scope optional (for example `docs: clarify manual installation`).
- You may use read-only git commands (status, log, diff) to understand the state of the repository.

## Skills

- Skills are written in English, for any user: no personal paths, vaults, agents, or configurations inside skill files.
- Use a `cb-`-prefixed kebab-case ID for each skill, matching its directory, frontmatter `name`, and HTTP catalog entry.
- Each skill follows the shared pattern: a `SKILL.md` with the loop contract and a `references/` folder anchored to primary sources.
- Keep skills portable across OpenCode, Claude Code, Codex, and GitHub Copilot. Use standard Agent Skills frontmatter and relative links to bundled resources. Describe the required behavior in terms of capabilities; make harness-specific tool names optional examples and give a practical fallback when a capability is unavailable.
- Verify changed skills in the available harnesses and report any compatibility checks you could not run.
- When adding a skill, update `skills/index.json` and the tree in `README.md`.
