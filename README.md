# cb-skills

A package of portable Agent Skills. Each skill is a folder with a `SKILL.md` that works with any client that supports the format — OpenCode, VS Code/Copilot, and others.

License: [MIT](LICENSE).

## Skills

| Skill | What it does |
| --- | --- |
| `goal-loop` | Iteratively solve programming tasks with a plan–implement–verify loop. |
| `improve-seo` | Audit and improve the SEO of a site, component, or project, grounded in Google Search Central and Core Web Vitals. |
| `improve-a11y` | Audit and improve accessibility against WCAG 2.2, using Lighthouse and axe-core. |
| `teach-me` | Teach any topic from reliable sources as a short, didactic lesson, with a rule for saving it to Markdown. |
| `pr-message` | Write a pull request title and body from the changes on the current branch. |
| `make-prototype` | Build a throwaway clickable prototype of an app's screens: plain HTML/CSS/JS, no build step. |
| `plan-handoff` | Use a more capable model to write a step-by-step Markdown plan that a less capable model can execute. |

## Agents

OpenCode agent definitions for the phased-delegation workflow: a `coordinator` primary agent that plans and reviews, and a `local-worker` subagent that executes phases on a local model. Agents are not skills — no catalog entry, no version. Installation (symlinks into `~/.config/opencode/agents/` or `.opencode/agents/`), usage, and adaptation to other harnesses are documented in [`agents/README.md`](agents/README.md).

## Structure

```
cb-skills/
├── AGENTS.md              ← rules for agents working in this repository
├── LICENSE
├── README.md
├── agents/                ← canonical OpenCode agent definitions
│   ├── README.md          ← install, usage, and harness-adaptation docs
│   ├── coordinator.md     ← primary agent: plans phases, delegates, reviews
│   └── local-worker.md    ← subagent: executes and self-verifies phases
└── skills/                ← package root (local source + base of the HTTP catalog)
    ├── index.json         ← HTTP catalog (used by OpenCode)
    ├── goal-loop/
    │   └── SKILL.md
    ├── improve-seo/
    │   ├── SKILL.md
    │   └── references/    ← Google Search Central, Core Web Vitals, structured
    │                         data, and audit tooling guides
    ├── improve-a11y/
    │   ├── SKILL.md
    │   └── references/    ← WCAG 2.2, common fixes, and tools (Lighthouse,
    │                         axe-core) with a manual checklist
    ├── teach-me/
    │   ├── SKILL.md
    │   └── references/    ← reliable-source hierarchy, didactic lesson
    │                         structure, and Markdown saving rules
    ├── pr-message/
    │   ├── SKILL.md
    │   └── references/    ← reviewer message template and git commands to
    │                         gather the branch changes
    ├── make-prototype/
    │   ├── SKILL.md
    │   └── references/    ← recommended stack (HTML/CSS/JS, Tailwind CDN, React CDN)
    │                         and screen patterns, sample data, and states
    └── plan-handoff/
        ├── SKILL.md
        └── references/    ← phase template and execution gates
```

Each skill is a folder with a `SKILL.md`. Paths inside a skill are relative to its folder. A skill's ID is determined by the path (for example `skills/goal-loop/SKILL.md` → ID `goal-loop`), not by the frontmatter.

## Usage

### OpenCode

Add the `skills/` root as a source in any `opencode.json` / `opencode.jsonc`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["~/path/to/cb-skills/skills"]
}
```

Config changes are reloaded on the fly; no restart is needed.

An HTTP catalog is also supported: a base URL with an `index.json` file (here, `skills/index.json`). For each entry, OpenCode downloads the files from `<base-url>/<name>/<file>`. When a skill's files change, increment its `version` so the cache refreshes.

To serve it, for example:

```sh
cd skills && python3 -m http.server 8080
```

and consume it with `"skills": ["http://<host>:8080/"]`.

### Other clients

Copy or link the `skills/` folder — or a single skill folder — to the location where the client looks for skills (its user or project skills directory, depending on the client). Each folder contains everything the skill needs: the `SKILL.md` and its `references/`.

## Adding a new skill

1. Create `skills/<name>/SKILL.md` with a kebab-case ID (1–64 characters, matching the folder).
2. Write frontmatter with a `description` (without it, the skill is not advertised to the model).
3. Add the entry in `skills/index.json` with `version: "0.1.0"` (semver, no `v` prefix).
4. From the second modification of a skill onward, increment its `version` (for example `0.1.0` → `0.1.1`).
