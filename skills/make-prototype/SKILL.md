---
name: make-prototype
description: Build a throwaway visual prototype of the screens of a project — clickable HTML pages with realistic sample data, no build step, no dependencies. Use when the user knows what the screens of an app or site should look like and wants to see them, click through them, and iterate before writing real code, or says "make a prototype", "mock up these screens", or "show me what this will look like".
license: MIT
compatibility: Portable Agent Skills format for VS Code/Copilot, OpenCode, and other clients that support SKILL.md. Requires file write access; a browser or screenshot tool is used when available to show the result.
metadata:
  workflow: understand-build-review-loop
  domain: prototyping
---

# Make a Prototype

Iterate toward a clickable prototype of the screens the user has in mind until one of these terminal conditions is reached:

- The user confirms the prototype reflects what they imagined and considers it finished.
- The user explicitly cancels or changes the task.
- The current harness enforces a hard tool, time, context, or step limit; when that happens, report the exact loop state and the next action needed so the prototype can be continued in a later session.

## Loop Contract

The loop always has exactly three phases, in this order:

1. Understand the Screens
2. Build
3. Review and Iterate

Enter each phase only after the previous one is complete. When the user requests changes, refine the existing prototype; do not restart it. A prototype is meant to outlive a single session: it lives in its own folder and can be picked up again later.

Maintain a concise loop state in the conversation or available memory:

- Screens: the list of screens, what each shows, and the flow between them.
- Fidelity and style: wireframe or high fidelity, and the visual reference agreed with the user.
- Location: the folder where the prototype lives.
- Language: the language of the prototype's text.
- Current phase: Understand the Screens, Build, or Review and Iterate.

## Phase 1: Understand the Screens

1. Check whether a prototype folder already exists in the agreed or conventional location; when it does, read it and resume from what was built instead of starting over.
2. Establish the screens and the flow: what each screen shows, in what order the user moves between them, and which states matter (empty, loading, error) for the screens that have them.
3. Agree the fidelity: a fast grey wireframe to validate structure, or a high-fidelity version close to the final look. Ask for a visual reference when the user has one (a similar site, a brand style, "clean and modern"); when they do not, choose a neutral, modern look and say so.
4. Detect the target: mobile, desktop, or both.
5. When the prototype lives inside a project, inspect the project's stack: if it uses React, build the prototype with React from a CDN so it feels close to the final code; if it already has a design system or styling conventions, borrow them.
6. Ask where the prototype should be saved, offering the project's `prototype/` folder as the default; confirm the location before writing anything. When there is no project, use a `prototype/` folder in the working directory.
7. Use English for the prototype's text by default and offer the user to change the language.

A pass is complete only when you can state the list of screens and flow, the fidelity and style, the confirmed location, and the text language.

## Phase 2: Build

Follow `references/prototype-stack.md` for the stack and `references/screen-patterns.md` for the structure. The non-negotiables:

1. Plain openable files only: one HTML page per screen plus a shared stylesheet and a sample-data script, all in the prototype folder. No build step, no installed dependencies, no framework setup.
2. Use Tailwind from a CDN when it speeds up the styling; use React from a CDN only when the project uses React.
3. Fill every screen with realistic sample data — plausible names, dates, amounts, and content; a prototype with fake-looking data is judged wrongly.
4. Make the navigation between screens actually work with links, including the states that matter for the flow (empty, loading, error).
5. Keep it iterable: shared styles in one place, small files, one screen per page, so any change touches one file.
6. Give every interactive element and important content region a stable, descriptive ID, and include in the folder the numbered-badge debug script and the prototype `README.md`, so any element can be referenced precisely during iteration.

Build is complete only when every agreed screen exists, the navigation works, and the prototype can be opened in a browser without any setup.

## Phase 3: Review and Iterate

1. Show the result: when the harness has a browser or screenshot tool (for example a Playwright or Chrome DevTools tool), take a screenshot of each screen and show them to the user; when it does not, tell the user how to open the prototype (serve the folder with a simple static server such as `python3 -m http.server`, or open the entry page directly).
2. Alongside the result, list the key elements by number — interactive elements and important content regions, up to about twenty — so the user can reference them precisely ("make button 1 red"), and mention the debug mode (the `?debug=1` URL flag or the corner button) for browsing the prototype with the numbers visible.
3. Ask how the user wants to proceed: adjust something, add or change a screen, or consider it finished.
4. When changes are requested, apply them to the existing prototype and show the result again; when a change renumbers any element, say so explicitly in the next review so old references are never silently wrong.
5. When the user confirms the prototype is finished, stop the loop with a short summary of the screens built and where they live.
6. When the prototype has been used to implement the real application and the user says it served its purpose, ask whether the prototype folder can be deleted so no residue is left behind; delete it only after an explicit yes, and never on your own initiative.

## Reliability Rules

- The prototype is throwaway by design: no production-quality code, no premature abstraction, no features beyond what the screens need.
- Touch nothing outside the prototype folder; the project's real code is never modified by this skill.
- Keep the prototype openable without setup at every point in the loop; when a change would require a build step, do it another way.
- When a screen cannot be represented faithfully with static files (for example a screen that depends on live data), build the closest static approximation and say what it does not show.

## Portable Harness Notes

Map each phase to the tools the current harness exposes (file write, terminal, browser, screenshot). The required behavior is the loop, not a specific tool name. When no browser or screenshot tool exists, the review step becomes instructions for the user to open and check the prototype themselves.
