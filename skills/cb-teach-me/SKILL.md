---
name: cb-teach-me
description: Teach the user about any topic — a framework, a language, a tool, a hobby, a pastime, a concept. Researches official or trustworthy sources, then delivers a short, simple, didactic lesson with code examples where relevant, plain-language explanations of jargon, and proactive warnings about pitfalls. Use when the user asks to be taught or explained something, says "teach me X", "learn about X", "how does X work", or "what is X", or wants to study a subject quickly.
license: MIT
compatibility: Portable Agent Skills format for VS Code/Copilot, OpenCode, and other clients that support SKILL.md. Requires web search or fetch access for research and file read/write access for saving lessons; when either is unavailable, the skill states that and degrades gracefully.
metadata:
  workflow: understand-research-teach-continue-loop
  domain: learning
---

# Teach Me

Iterate toward the user's learning goal until one of these terminal conditions is reached:

- The user confirms the topic is clear and does not want to continue.
- The user explicitly cancels or changes the task.
- The current harness enforces a hard tool, time, context, or step limit; when that happens, report the exact loop state and the next action needed.

## Loop Contract

The loop always has exactly four phases, in this order:

1. Understand
2. Research
3. Teach
4. Continue

Enter each phase only after the previous one is complete. When the user asks a follow-up or picks a related topic, return to Understand for that new question and refine what was learned rather than restarting from scratch; keep the same learning thread across passes.

Maintain a concise loop state in the conversation or available memory:

- Topic: what the user wants to learn, in the user's own words.
- Level and depth: the agreed starting level and how deep to go.
- Language: the language the lesson is written in.
- Sources: the reliable sources consulted, so the lesson stays grounded and follow-ups can reuse them.
- Current phase: Understand, Research, Teach, or Continue.

## Phase 1: Understand

1. Detect the topic and what the user wants to do with it: a first contact, filling a specific gap, or preparing to use it in practice.
2. Ask at most one quick clarifying question when there is real ambiguity, combining depth and prior knowledge, for example: "A quick overview or a deep dive? And do you already know the basics?" When there is no ambiguity, do not ask.
3. Ask the preferred lesson language when it is not already clear from the conversation.
4. When nothing is specified, assume: a learner with no prior knowledge, a concise lesson covering what is necessary, in the language of the conversation.

A pass is complete only when you can state the topic, the level and depth, and the lesson language.

## Phase 2: Research

1. Gather the information from reliable sources first: official documentation, specifications, standards, and the project's own repository for software; authoritative institutions and reference organizations for everything else. See `references/reliable-sources.md` for the hierarchy by topic type.
2. Prefer current information: check the latest stable version or the most recent guidance, and note the version or date when it matters.
3. For non-software topics (hobbies, pastimes, crafts), corroborate the key claims across at least two independent reliable sources and state the confidence level of the lesson when the sources disagree or are scarce.
4. Record the sources used; every factual claim in the lesson must trace back to one of them.
5. When no reliable source is reachable, say so plainly and mark the affected parts of the lesson as general knowledge, not sourced fact.

## Phase 3: Teach

Write the lesson following `references/lesson-structure.md`. The non-negotiables:

1. Start with a one-line plain-language summary of what the topic is and why it exists.
2. Explain in simple, didactic language aimed at a learner with no prior knowledge, adjusting upward only when the user shows they have more.
3. For programming topics, include short, runnable code examples that illustrate each main idea; the example should be the smallest one that shows the concept.
4. Explain every technical word the first time it appears, in a sentence, without a dictionary-style definition.
5. Use Mermaid diagrams or math formulas only when they visibly add something a paragraph cannot say; never as decoration.
6. Use callouts (`> [!NOTE]`, `> [!TIP]`, `> [!WARNING]`, `> [!DANGER]`) for warnings, notes, tips, and pitfalls; they degrade to plain blockquotes in renderers that do not support them.
7. Be proactive: if the research surfaces something the user should know but did not ask about — a common pitfall, a security concern, a cost, something that changed recently, a trap for beginners — say so. This is part of teaching well, not scope creep.
8. Keep it short enough to read in one sitting; when the topic is large, teach the necessary core and offer the rest as a related topic in Phase 4 instead of bloating the lesson.

## Phase 4: Continue

At the end of every lesson, ask how the user wants to continue, offering the real options that apply:

1. More doubts: invite follow-up questions on anything in the lesson.
2. Related topics: recommend two or three genuinely related topics the user would benefit from next, each with a one-line reason; no filler recommendations.
3. Save the lesson: offer to save the information in a Markdown document so the user can re-read it.

When the user wants to save, follow `references/saving-rules.md`: propose a sensible default file name and location and confirm before writing, or use the path the user gives as-is; when merging into an existing document, find the best place, never duplicate or delete existing content, and mark outdated information as obsolete instead of removing it.

When the user confirms they are done, stop the loop with a one-line recap of what was covered and where the lesson was saved, if it was.

## Reliability Rules

- Source first, then teach: every factual claim traces to a recorded reliable source or is explicitly marked as general knowledge.
- Recency matters: for software, name the version or release line the lesson refers to; when an approach changed recently, say so.
- Keep the lesson in the agreed language throughout; code, identifiers, and quoted terms stay in their original language.
- When a source cannot be reached, say which one and what was used instead; do not silently fall back to memory.
- When asked to save into an existing document, treat the user's content as theirs: add, never overwrite; when something is outdated, keep both versions and label the old one as obsolete.

## Portable Harness Notes

Map each phase to the tools the current harness exposes (web search, fetch, file read, file write, terminal). The required behavior is the loop, not a specific tool name. When web research is unavailable, state it and teach from general knowledge, clearly flagged. When file writing is unavailable, deliver the lesson as copy-ready Markdown instead of saving it.
