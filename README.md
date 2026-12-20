# Celticbytes SKILLS (and more)

A package of portable Agent Skills. Each skill is a folder with a `SKILL.md` that works with any client that supports the format — OpenCode, VS Code/Copilot, and others.
This package also include other tools like agents.

License: [MIT](LICENSE).

## Skills

| Skill | What it does |
| --- | --- |
| `cb-goal-loop` | Iteratively solve programming tasks with a plan–implement–verify loop. |
| `cb-improve-seo` | Audit and improve the SEO of a site, component, or project, grounded in Google Search Central and Core Web Vitals. |
| `cb-improve-a11y` | Audit and improve accessibility against WCAG 2.2, using Lighthouse and axe-core. |
| `cb-improve-llamacpp-config` | Benchmark and tune one local llama.cpp model for faster generation while checking context, memory, and answer quality. |
| `cb-teach-me` | Teach any topic from reliable sources as a short, didactic lesson, with a rule for saving it to Markdown. |
| `cb-pr-message` | Write a pull request title and body from the changes on the current branch. |
| `cb-make-prototype` | Build a throwaway clickable prototype of an app's screens: plain HTML/CSS/JS, no build step. |
| `cb-app-screenshots` | Frame real product captures locally, verify every visible pixel and review before publishing. |
| `cb-plan-handoff` | Use a more capable model to write a step-by-step Markdown plan that a less capable model can execute. |

In OpenCode, type `@cb-` in the prompt to find the package's skills, or mention one directly, such as `@cb-improve-seo`.

## Agents

OpenCode agent definitions for the phased-delegation workflow. Get one checkout or ZIP of this repository and install, update, and remove both agents together — they are one unit. They are OpenCode agent profiles, not skills: no catalog entry, and the `skills` CLI does not manage them. The pair shares a single version, [`agents/VERSION`](agents/VERSION), with its history in [`agents/CHANGELOG.md`](agents/CHANGELOG.md).

| Agent | What it does | Pair dependency |
| --- | --- | --- |
| [`coordinator`](agents/coordinator.md) | Investigates the task, prepares the entire plan, delegates it to one local worker, and reviews the finished result. | **Requires local-worker** |
| [`local-worker`](agents/local-worker.md) | Executes and self-verifies phases in order, reporting only completion or a blocker. | **Requires coordinator** |

Installation: [Agents](#agents-opencode-v2) below. Config, usage, and adaptation to other harnesses: [`agents/README.md`](agents/README.md).

## Structure

```
cb-skills/
├── AGENTS.md              ← rules for agents working in this repository
├── LICENSE
├── README.md
├── agents/                ← canonical OpenCode agent definitions
│   ├── README.md          ← install, usage, and harness-adaptation docs
│   ├── VERSION            ← shared semver of the agent pair
│   ├── CHANGELOG.md       ← version history of the agent pair
│   ├── coordinator.md     ← primary agent: plans phases, delegates, reviews
│   └── local-worker.md    ← subagent: executes and self-verifies phases
└── skills/                ← package root (local source + base of the HTTP catalog)
    ├── index.json         ← HTTP catalog (used by OpenCode)
    ├── cb-goal-loop/
    │   └── SKILL.md
    ├── cb-improve-seo/
    │   ├── SKILL.md
    │   └── references/    ← Google Search Central, Core Web Vitals, structured
    │                         data, and audit tooling guides
    ├── cb-improve-a11y/
    │   ├── SKILL.md
    │   └── references/    ← WCAG 2.2, common fixes, and tools (Lighthouse,
    │                         axe-core) with a manual checklist
    ├── cb-improve-llamacpp-config/
    │   ├── SKILL.md
    │   └── references/    ← discovery, benchmark protocol, and INI preset template
    ├── cb-teach-me/
    │   ├── SKILL.md
    │   └── references/    ← reliable-source hierarchy, didactic lesson
    │                         structure, and Markdown saving rules
    ├── cb-pr-message/
    │   ├── SKILL.md
    │   └── references/    ← reviewer message template and git commands to
    │                         gather the branch changes
    ├── cb-make-prototype/
    │   ├── SKILL.md
    │   └── references/    ← recommended stack (HTML/CSS/JS, Tailwind CDN, React CDN)
    │                         and screen patterns, sample data, and states
    ├── cb-app-screenshots/
    │   ├── SKILL.md
    │   ├── references/    ← capture, privacy and tool verification
    │   └── scripts/       ← local PNG framing and pixel checks
    └── cb-plan-handoff/
        ├── SKILL.md
        └── references/    ← phase template and execution gates
```

Each skill is a folder with a `SKILL.md`. Paths inside a skill are relative to its folder. The folder and the frontmatter `name` both use the same ID (for example `skills/cb-goal-loop/SKILL.md` → `cb-goal-loop`).

## Installation

Skills can be installed with the `skills` CLI, by copying or linking folders, or (OpenCode only) through the published HTTP catalog. The agents are installed separately, and always as a pair.

### Skills

The CLI methods below need Node.js 22.20 or newer ([command reference](https://github.com/vercel-labs/skills/blob/v1.10.1/docs/commands.md)). Installs target the current project by default; add `--global` to make them available in every project. `--agent opencode` targets OpenCode — change it to target another supported client, or omit both `--agent` and `--yes` to choose interactively.

#### Install all skills

```sh
npx skills add Celtic-Bytes/cd-skills --agent opencode --skill '*' --yes
```

#### Install one skill

```sh
npx skills add Celtic-Bytes/cd-skills --agent opencode --skill cb-goal-loop --yes
```

#### Manual installation

Works with any client that reads the Agent Skills format. First get the source: on GitHub, choose **Code** → **Download ZIP** and extract it, or use an existing checkout of this repository. Then copy whole skill folders into the skills directory of your client:

| Client | Project | Personal / global | Docs |
| --- | --- | --- | --- |
| OpenCode | `.opencode/skills/` | `~/.config/opencode/skills/` | [OpenCode — Skills](https://opencode.ai/docs/skills/) |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | [Claude Code — Where skills live](https://code.claude.com/docs/en/skills#where-skills-live) |
| GitHub Copilot (VS Code with the Copilot harness, and Copilot CLI) | `.github/skills/` | `~/.copilot/skills/` | [VS Code — Skill locations](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference#skill-locations) · [Copilot CLI — Add skills](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) |
| Codex | `.agents/skills/` | `~/.agents/skills/` | [Codex — Where Codex loads local skills](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) |

`~` is your home directory; project paths are relative to the root of the project you want to use the skills in. When `XDG_CONFIG_HOME` is set, OpenCode uses `$XDG_CONFIG_HOME/opencode/` instead of `~/.config/opencode/` for the personal path — the same applies to the agents table below. If the destination folder does not exist yet, create it. A full example for a project install: `.github/skills/cb-goal-loop/SKILL.md`.

- Install every folder under `skills/` for all skills, or just one folder (e.g., `cb-goal-loop/`) for a single skill.
- Copy each folder intact — `SKILL.md` plus `references/` and any supporting files — so its internal paths stay valid, and leave unrelated files in the destination alone.
- Avoid duplicate installs: one copy per client is enough; the same skill installed twice for one client (e.g., in both the project and the personal directory) can conflict.

OpenCode alternative — no copying: point the config at a checkout instead. Add `"~/path/to/cb-skills/skills"` to the `skills` array in any `opencode.json` / `opencode.jsonc` (merge with existing entries). Config changes are reloaded on the fly. Symlinking the folders works like copying.

#### HTTP catalog

OpenCode only, and no Node.js needed. Add the published catalog to the `skills` array in any `opencode.json` / `opencode.jsonc`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": [
    "https://raw.githubusercontent.com/Celtic-Bytes/cd-skills/main/skills/"
  ]
}
```

Merge this URL into an existing `skills` array rather than replacing it. OpenCode reads `skills/index.json` from that URL and uses it to download the files of each skill — no CLI, no Node.js, no local checkout. The catalog carries skills only; install the agents separately (below).

### Agents (OpenCode V2)

The two agents are a pair: `coordinator` can only delegate to `local-worker`, so always install (and later update or remove) both files together — there is no single-agent setup. They are Markdown agent profiles, not skills, so the `skills` CLI above does not manage them. OpenCode discovers agents in `~/.config/opencode/agents/` (all projects) and `.opencode/agents/` (project); the agent ID is the file name without the extension.

#### Method 1 — Git checkout with symlinks

Single source of truth: the links always serve the current contents of the checkout. First get a checkout — skip this if you already have one, since `git clone` refuses to run into a non-empty directory:

```sh
git clone https://github.com/Celtic-Bytes/cd-skills.git "$HOME/cd-skills"
```

Then install the pair — paste the whole sequence at once. It runs in a subshell, so a failure stops the sequence but not your shell; it verifies both source files and both destination names before creating anything, and stops with a message on any conflict, so it never overwrites an existing agent. For a project-only install, change `dest` as marked in the script and run it from the project root:

```sh
(
set -e
src="$HOME/cd-skills/agents"   # adjust if your checkout lives elsewhere
dest="${XDG_CONFIG_HOME:-$HOME/.config}/opencode/agents"
# Project install: dest=".opencode/agents"

# Both source files must exist before anything is created.
for name in coordinator.md local-worker.md; do
  [ -f "$src/$name" ] || { echo "missing source: $src/$name" >&2; exit 1; }
done

# Both destination names must be free: -e catches files and directories,
# -L catches links whose target is gone.
for name in coordinator.md local-worker.md; do
  if [ -e "$dest/$name" ] || [ -L "$dest/$name" ]; then
    echo "$dest/$name already exists - choose another scope (project vs global) or resolve it yourself first" >&2
    exit 1
  fi
done

mkdir -p "$dest"
if ! ln -s "$src/coordinator.md" "$dest/coordinator.md"; then
  echo "could not create the link $dest/coordinator.md" >&2; exit 1
fi
if ! ln -s "$src/local-worker.md" "$dest/local-worker.md"; then
  # Both names were free above, so this removes only a link this command just created.
  rm -f "$dest/coordinator.md"
  echo "could not create the link $dest/local-worker.md - removed the coordinator.md link created above" >&2
  exit 1
fi
)
```

The sequence is not transactional: if an unexpected failure leaves a link behind, it removes only the link it created. If a destination name is taken, do not delete an agent you did not install just to retry — use the other scope (project vs global) or resolve the existing file yourself.

#### Method 2 — Manual download/copy

On GitHub, choose **Code** → **Download ZIP** and extract it, or use any checkout of this repository. Both files must come from the same version: the same ZIP, checkout, or commit. Before copying, check that neither `coordinator.md` nor `local-worker.md` exists at the destination shown in the OpenCode row of the table below: unlike `ln -s`, `cp` overwrites silently. If either name is taken, use the other scope or resolve the conflict yourself. Then copy `agents/coordinator.md` and `agents/local-worker.md` — exact names, unmodified — into the destination. Copy only these two files: `VERSION` and `CHANGELOG.md` stay in the source repository, and no other Markdown goes into the discovery directory — OpenCode would discover any extra file there as another agent. Copying the pair verbatim is an OpenCode-only option.

After installation, compare both profiles with a trusted ZIP or clean checkout of the expected revision. For symlinks, use a separate reference copy: comparing a link with its own target cannot detect local edits. Adjust `src` and `dest` for your installation:

```sh
src="/path/to/reference/agents"
dest="${XDG_CONFIG_HOME:-$HOME/.config}/opencode/agents"  # or .opencode/agents for a project install

cmp "$src/coordinator.md" "$dest/coordinator.md" &&
  cmp "$src/local-worker.md" "$dest/local-worker.md" &&
  version=$(cat "$src/VERSION") &&
  [ -n "$version" ] &&
  printf 'Verified agent pair: %s\n' "$version"
```

If either profile differs or the reference version is missing, treat the installed version as unknown. The profiles still work without version metadata.

For other harnesses, the directories below are **adaptation targets**, not drop-in destinations: agent formats, permission models, and security boundaries differ, and no equivalent coordination or guardrails are promised. Never copy the OpenCode pair there verbatim; derive adapted files from the canonical bodies, keep both roles, and review the allowed tools and delegation rules before use.

| Harness | Project | Personal / global | Format |
| --- | --- | --- | --- |
| OpenCode | `.opencode/agents/` | `~/.config/opencode/agents/` | Native `.md` — copy both files unmodified, from the same revision |
| Claude Code | `.claude/agents/` | `~/.claude/agents/` | Adapt the Markdown with Claude Code frontmatter (`name`, `description`, `tools`, permissions) — [subagents docs](https://code.claude.com/docs/en/sub-agents); adaptation guide: [`agents/README.md`](agents/README.md#limitations-and-other-harnesses) |
| GitHub Copilot (Copilot CLI, and VS Code with the Copilot harness) | `.github/agents/` | `~/.copilot/agents/` | `.agent.md` with adapted frontmatter — [create custom agents for the CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli) · [custom agent file reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference) |
| Codex | `.codex/agents/` | `~/.codex/agents/` | Convert to `.toml` — [Codex — subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) |

`~` is your home directory; project paths are relative to the root of the project you want to use the agents in. (VS Code's Local harness — deprecated — stores user-level agents in VS Code profile storage instead of a folder.)

#### Default model for `local-worker`

> Optional: `coordinator` uses the worker model you request, then the default configured for `local-worker`. It asks which model to use only when neither is set.

After installing, set the worker's model in `opencode.json` / `opencode.jsonc`: the global file (`~/.config/opencode/`, or `$XDG_CONFIG_HOME/opencode/` when set) applies to every project; the project's own `opencode.json` / `opencode.jsonc` (or `.opencode/opencode.json`) applies to a single project. Merge the entries into existing settings rather than replacing the file. Use the `provider/model` ID of a local chat model that supports tools — without a configured model, the subagent inherits the session model. For a local llama.cpp server, register the provider and its model, then point the agent at it:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": [
    // ... existing skill entries
  ],
  "agents": {
    "local-worker": {
      "model": "llama.cpp/qwen4-35b-vision"
    }
  },
  "providers": {
    "llama.cpp": {
      // ... existing provider settings
      "models": {
        "qwen4-35b-vision": {
          // ... existing model settings
        }
      }
    }
  }
}
```

If the provider and model are already registered under these IDs, only the `agents.local-worker` entry is needed. Optionally set `default_agent` to `coordinator` to start new sessions on the coordinator.

Verify discovery with `opencode debug agents` — `coordinator` should appear as `primary` and `local-worker` as `subagent`; use `/reload` in the TUI if changes are not picked up. Config details and usage: [`agents/README.md`](agents/README.md#installation-opencode-v2).

## Updating

### Skills

**Migrating to `cb-` IDs:** Update any prompts or configuration that refer to the old IDs. If you installed with the `skills` CLI or copied or linked individual folders, install the prefixed skills and remove the old copies or links from the same scope. A configured checkout directory or HTTP catalog URL can stay as is; it exposes the new IDs when its contents are updated.

- **CLI**: `npx skills update --project --source Celtic-Bytes/cd-skills` (use `--global` instead of `--project` for a global install); `npx skills check` reports available updates without installing. An update refreshes the installed skills but does not add skills published after your install — re-run the add-all command above if you want those.
- **Manual**: refresh the same folders from a newer checkout or ZIP, keeping each skill's `references/` and any local edits. If you linked to a local checkout, update that checkout (`git -C "$HOME/cd-skills" pull --ff-only`, adjusting the path if your checkout lives elsewhere) and the links serve the new files.
- **HTTP catalog**: nothing to reinstall — OpenCode follows the catalog. It caches downloaded files and refreshes a skill when its `version` in `index.json` changes upstream; if a skill looks stale, check whether the catalog carries a new `version` (a cache question) before suspecting the source. The `version` exists only to invalidate that cache — it is not a runtime requirement of the skill.

### Agents (OpenCode)

Update both agents together:

- **Symlink install**: update the checkout you installed from (e.g., `git -C "$HOME/cd-skills" pull --ff-only`). Both links reflect the new files, but a running OpenCode service can miss changes to their targets.
- **Copy install**: fetch both files again from the same revision (the same ZIP or checkout) and replace both together. Back up local edits first — replacing a copy discards them. Afterwards, run the verification example from Method 2 above against the new source; an unverified or mixed install has an unknown version.

Keep both agents on the same revision. After updating, check the loaded prompts with `opencode debug agents`. If they still show the previous instructions, finish any pending permission requests or forms first, then use `/reload` in the TUI and check again. Reloading affects all loaded workspaces.

## Uninstalling

### Skills

- **CLI**: one skill — `npx skills remove cb-goal-loop`; everything installed from this repository — `npx skills remove Celtic-Bytes/cd-skills` (it removes only skills from that source). Add `--global` for a global install. Avoid `--all`: it strips lock-tracked skills from every agent, not just this repository.
- **Manual**: delete only the skill folders or links you installed at the destination. With symlinks, `rm` the link itself, never the folder it points to.
- **Config source**: if you added a local path or the HTTP URL to the `skills` array, remove only that entry.

### Agents (OpenCode)

Remove both agents together — they are one unit:

```sh
rm "${XDG_CONFIG_HOME:-$HOME/.config}/opencode/agents/coordinator.md" \
   "${XDG_CONFIG_HOME:-$HOME/.config}/opencode/agents/local-worker.md"
```

For a project install, remove the same two names under `.opencode/agents/` instead. Remove only these two entries: leave other files in the destination `agents/` directory untouched, and the canonical files in your checkout are unaffected. Optionally remove the `agents.local-worker` override (and `default_agent`) from your config, but only if you set them for this bundle. Use `/reload` if OpenCode still lists the agents.

## Adding a new skill

1. Create `skills/<name>/SKILL.md` with a `cb-`-prefixed kebab-case ID (1–64 characters, matching the folder).
2. Write frontmatter with a matching `name` and a `description` (without a description, the skill is not advertised to the model).
3. Add the entry in `skills/index.json` with `version: "0.1.0"` (semver, no `v` prefix).
4. Add the skill to the table and tree above. When a distributed skill's catalog files or `files` list change, bump its catalog `version` as part of the change. See [`AGENTS.md`](AGENTS.md#versioning).
