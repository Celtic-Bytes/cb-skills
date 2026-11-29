# Agents

Canonical OpenCode agent definitions for the phased-delegation workflow. These are **agents, not skills**: they are named assistant profiles (system prompt + mode + permissions) that OpenCode runs, not task folders the model loads on demand. They have no `index.json` entry and no version — see the repository `AGENTS.md` for the rules that apply to skills only.

| File | Mode | Role |
| --- | --- | --- |
| `coordinator.md` | `primary` | Plans work in phases, delegates each phase to a `local-worker` on a local model, and reviews the finished plan once. |
| `local-worker.md` | `subagent` | Executes the assigned phases one by one, self-verifying each before moving on. Never launches further subagents or Git commits. |

The coordinator's `permissions` allow it to launch `local-worker` only; both agents deny `git commit` invocations. Treat these as workflow guardrails, not a security boundary (the agents still run with the user's system permissions).

## Installation (OpenCode V2)

OpenCode discovers Markdown agents in `~/.config/opencode/agents/` (all projects) and in `.opencode/agents/` (project, searched from the current directory up to the filesystem root). The agent ID is the file name without extension.

For a single source of truth, install these canonical files as **symlinks** (verified: OpenCode resolves symlinked agent files and loads their content):

```sh
# Global — available in every project
mkdir -p ~/.config/opencode/agents
ln -s /path/to/cb-skills/agents/coordinator.md ~/.config/opencode/agents/coordinator.md
ln -s /path/to/cb-skills/agents/local-worker.md ~/.config/opencode/agents/local-worker.md

# Or per project
mkdir -p .opencode/agents
ln -s /path/to/cb-skills/agents/coordinator.md .opencode/agents/coordinator.md
ln -s /path/to/cb-skills/agents/local-worker.md .opencode/agents/local-worker.md
```

Plain `ln -s` refuses to overwrite an existing destination, so nothing is replaced automatically: if a file or link with the same name already exists there, review its content and remove it explicitly (`rm <file>`) before creating the link. Edit the canonical file in this repository; the links always see the current version. OpenCode reloads agent files on save; use `/reload` in the TUI to force a reload.

To make the coordinator the default primary agent, set it in any `opencode.json` / `opencode.jsonc`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "default_agent": "coordinator"
}
```

Verify discovery with:

```sh
opencode debug agents
```

`coordinator` should appear with `mode: primary` and `local-worker` with `mode: subagent`.

## Usage

Start a session on the coordinator (or select it; it is the default if configured). Pick the powerful model for the session, then request the work. The coordinator writes the plan and dispatches `local-worker` sessions with an explicit local model; you can name the local model in chat (for example "delegate this to `llama.cpp/<model>`"). Say "no subagents" to have the powerful model do the work directly.

## Limitations and other harnesses

- The **Markdown body is portable** (it is the system prompt). The **frontmatter is OpenCode-specific**: `mode` and the `permissions` list of `{action, resource, effect}` rules are defined by OpenCode's agent format.
- There is **no automatic cross-harness compatibility**: OpenCode does not read Claude Code agent directories, and Claude Code ignores OpenCode's `mode`/`permissions` fields.
- To adapt these agents for **Claude Code**, write `.claude/agents/<name>.md` files with the same body plus Claude Code frontmatter: `name` and `description` (both required), and capabilities via `tools` / `disallowedTools` / `permissionMode`. The Git-commit guardrails that use OpenCode's shell-resource rules must be re-expressed there (for example a `Bash(git commit *)` deny rule in `settings.json` permissions), since Claude Code has no per-agent shell-pattern permissions.
- Keep one canonical body per agent in this repository; when you adapt it for another harness, derive the new file from here and note the differences.

Official documentation: [OpenCode — Agents](https://opencode.ai/docs/agents/) · [OpenCode — Config](https://opencode.ai/docs/config/) · [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents)
