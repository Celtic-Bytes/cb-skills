# Lesson Structure — Template and Formatting Rules

The shape of a good lesson for a learner with no prior knowledge. Follow the skeleton, keep it short, and cut anything that does not teach.

## Skeleton

1. **One-line summary.** What the topic is and why it exists, in plain language. No jargon.
2. **The core idea.** The single mental model the learner needs first. One or two short paragraphs.
3. **Main concepts.** Each concept gets: a name, a one-sentence explanation in plain language, and — for programming — a minimal code example. Three to five concepts is the working maximum for one lesson; more belongs in a follow-up.
4. **A worked example (programming only).** One small, complete, runnable example that ties the concepts together. Smallest example that works; no boilerplate, no features that are not explained.
5. **Pitfalls and warnings.** What trips up beginners: common mistakes, security concerns, costs, things that changed recently. Use callouts.
6. **Recap.** Two to three bullet points the learner should remember.

## Length Rules

- A lesson should be readable in one sitting; aim for the shortest version that still covers what is necessary.
- When the topic is large, teach the core and list the rest as related topics at the end instead of expanding the lesson.
- Never pad: no filler introductions, no restating the same idea twice, no "in conclusion" essays.

## Jargon Rule

- Every technical word gets a one-sentence plain-language explanation the first time it appears.
- Explain it in context ("a webhook is a way for site A to tell site B when something happened"), not as a dictionary entry.
- After the first explanation, use the term freely.

## Code Examples

- Smallest runnable example that illustrates the concept; nothing more.
- One concept per example; do not pack three ideas into one block.
- The language of the example must match the topic the user asked about.
- A short comment in the example is allowed; a paragraph of comments is not.

## Diagrams and Formulas

- Use a Mermaid diagram only when structure or flow that a paragraph cannot say clearly is the point (for example "how these three parts talk to each other").
- Use a math formula only when the topic genuinely is quantitative; always follow it with a one-sentence plain-language restatement.
- Both are tools, not decoration: if removing the diagram would lose nothing, remove it.

## Callouts

Use the GitHub/Obsidian-compatible callout syntax; in renderers that do not support it, they degrade to plain blockquotes and stay readable.

- `> [!NOTE]` — context the learner needs but is not the main point.
- `> [!TIP]` — a practical shortcut or good habit.
- `> [!WARNING]` — a common pitfall or thing to do carefully.
- `> [!DANGER]` — something that can cause real harm: data loss, security exposure, cost.

Do not stack more than two callouts in a row; when everything is a warning, nothing is.

## Proactive Warnings

If the research surfaces something important the user did not ask about — a beginner trap, a security concern, a recent breaking change, a hidden cost — include it as a callout in the Pitfalls section. Teaching well means flagging the potholes, not only answering the question.
