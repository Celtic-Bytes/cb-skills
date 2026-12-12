# Agents

Canonical OpenCode agent definitions for the phased-delegation workflow. These are **agents, not skills**: they are named assistant profiles (system prompt + mode + permissions) that OpenCode runs, not task folders the model loads on demand. They have no `index.json` entry and no version — see the repository `AGENTS.md` for the rules that apply to skills only.

| File | Mode | Role |
| --- | --- | --- |
| `coordinator.md` | `primary` | Investigates the task, prepares the entire plan, delegates it to one local worker, and reviews the finished result. |
| `local-worker.md` | `subagent` | Executes and verifies phases in order, reporting only completion or a blocker. |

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

Set the worker's model in `opencode.json` / `opencode.jsonc`. Replace `your-local-provider/your-model` with the ID of an available local chat model that supports tools. Optionally set `default_agent` to start new sessions on the coordinator:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "default_agent": "coordinator",
  "agents": {
    "local-worker": { "model": "your-local-provider/your-model" }
  }
}
```

Verify discovery with:

```sh
opencode debug agents
```

`coordinator` should appear with `mode: primary` and `local-worker` with `mode: subagent` and the intended local model. If the coordinator cannot verify a usable local model, it reports the configuration blocker.

## Usage

Start a session on the coordinator and select its model. For `local-worker`, your explicit choice (for example, “use Qwen 4 35B”) takes precedence over the worker's configured default. The coordinator checks that default before asking and asks only when neither source specifies a model. If it cannot check the configuration or use the selected model, it reports the blocker instead of falling back to the session model.

The coordinator groups questions that require your input, including any task questions it can identify when it asks for the model. It follows up only when new information exposes a blocker or a decision it needs you to make. It investigates the task and writes the plan before launching one `local-worker`.

For multi-phase work, the worker opens each phase only after verifying the previous one. It saves checkpoints to disk and continues without approval from the coordinator. The coordinator reviews the resulting changes after the final report, or intervenes if the worker is blocked.

## Limitations and other harnesses

- Reading one phase at a time limits how much plan text is loaded. It does not reset the session's context. OpenCode's [compaction](https://opencode.ai/docs/compaction) can help with accumulated history; checkpoints retain the exact phase and verification state. Compaction summaries use the session model by default, so a global `agents.compaction.model` override can send worker summaries to a paid model.
- The **Markdown body is portable** (it is the system prompt). The **frontmatter is OpenCode-specific**: `mode` and the `permissions` list of `{action, resource, effect}` rules are defined by OpenCode's agent format.
- There is **no automatic cross-harness compatibility**: OpenCode does not read Claude Code agent directories, and Claude Code ignores OpenCode's `mode`/`permissions` fields.
- To adapt these agents for **Claude Code**, write `.claude/agents/<name>.md` files with the same body plus Claude Code frontmatter: `name` and `description` (both required), and capabilities via `tools` / `disallowedTools` / `permissionMode`. The Git-commit guardrails that use OpenCode's shell-resource rules must be re-expressed there (for example a `Bash(git commit *)` deny rule in `settings.json` permissions), since Claude Code has no per-agent shell-pattern permissions.
- Keep one canonical body per agent in this repository; when you adapt it for another harness, derive the new file from here and note the differences.

Official documentation: [OpenCode — Agents](https://opencode.ai/docs/agents/) · [OpenCode — Config](https://opencode.ai/docs/config/) · [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents)
