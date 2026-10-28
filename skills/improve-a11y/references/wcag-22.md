# WCAG 2.2 — Structure and Priority Success Criteria

Primary source: https://www.w3.org/TR/WCAG22/ (quick reference: https://www.w3.org/WAI/WCAG22/quickref/). WCAG is the W3C standard that Lighthouse, axe-core, and legislation all reference; when a tool and the standard disagree, the standard wins.

## Structure

WCAG organizes requirements in four principles (POUR), 13 guidelines, and 87 success criteria:

| Principle | Meaning |
| --- | --- |
| Perceivable | Information and UI components must be presentable in ways users can perceive (text alternatives, contrast). |
| Operable | UI components must be operable (keyboard, enough time, navigable, target size). |
| Understandable | Information and operation must be understandable (language, predictable, input assistance). |
| Robust | Content must be robust enough for assistive technologies (valid structure, name/role/value). |

## Conformance Levels

- **Level A**: the minimum; a single failure blocks the whole page from conforming.
- **Level A + AA**: the standard industry conformance target and what most legislation requires. This is the default target of this skill.
- **Level AAA**: the maximum; not recommended as a global target, only for specific components when asked.

WCAG 2.2 added nine criteria over 2.1. The practical ones: `1.3.6 Identify Purpose` (autocomplete on form fields), `2.4.11 Focus Not Obscured` (focused element visible), `2.5.7 Dragging Movements` (single-pointer alternative to drag and drop), `2.5.8 Target Size (Minimum)` (24x24 CSS pixels), `3.3.7 Redundant Entry`, and `3.3.8 Accessible Authentication`.

## Priority Success Criteria

The criteria that most often appear in automated audits, with the concrete requirement:

| Criterion | Level | Requirement |
| --- | --- | --- |
| 1.1.1 Non-text Content | A | Every image, icon, and control has a text alternative; decorative images use an empty `alt`. |
| 1.3.1 Info and Relationships | A | Structure conveyed by presentation (headings, lists, tables, groups) is in the markup. |
| 1.4.1 Use of Color | A | Color is never the only way to convey information. |
| 1.4.3 Contrast (Minimum) | AA | Text has a contrast ratio of 4.5:1; large text (18pt / 14pt bold) 3:1. |
| 1.4.11 Non-text Contrast | AA | UI controls and graphical objects that convey meaning have 3:1 contrast against adjacent colors. |
| 2.1.1 Keyboard | A | All functionality is available from a keyboard. |
| 2.1.2 No Keyboard Trap | A | Focus can always leave a component with standard keys. |
| 2.4.3 Focus Order | A | Tab order follows a meaningful sequence. |
| 2.4.7 Focus Visible | AA | Keyboard focus indicator is always visible. |
| 2.5.8 Target Size (Minimum) | AA | Interactive targets are at least 24x24 CSS pixels. |
| 3.1.1 Language of Page | A | The document declares its language (`lang` on `<html>`). |
| 3.3.2 Labels or Instructions | A | Every input has a label or instruction, programmatically associated. |
| 3.3.3 Error Suggestion | AA | Errors suggest a correction. |
| 4.1.2 Name, Role, Value | A | Every control exposes its name, role, and state to assistive technology. |
| 4.1.3 Status Messages | AA | Dynamic status messages (form results, loading) are announced without stealing focus. |

For any criterion in a violation, read its full text and sufficient techniques at `https://www.w3.org/WAI/WCAG22/quickref/#<id>` before implementing the fix.
