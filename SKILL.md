---
name: titleforge
description: Angle-first headline generation for creators. Use when the user asks for titles, headlines, subject lines, or video titles for an article, post, newsletter, or video — especially when they want options that genuinely differ instead of rewordings of one idea.
---

# titleforge — Angle-First Headlines

The angle is the headline. Decide *from where* each headline looks at the
topic before writing a single word of it.

## Workflow

1. **Collect the brief.** Topic (or draft), audience, platform, and any facts
   the piece actually proves. If audience/platform are missing, ask once or
   state your assumption in one line and proceed.
2. **Spread the angles.** Pick distinct angles from the menu below — one per
   headline. Default batch: 10 headlines, 10 angles.
3. **Write one headline per angle.** Label each with its angle so the user
   can see the spread, not just the wording.
4. **Score the finalists** on clarity, curiosity, credibility, platform fit
   (see `prompts/scoring-rubric.md`). Recommend one, with one line on why.
5. **Offer a second round** only on the winning angle: 3–5 wording variants
   of that angle, not a fresh scatter.

## Angle menu

| Angle | Looks at the topic from… | Shape |
|---|---|---|
| mistake | a costly error | "The X Mistake That Quietly Costs You the Most" |
| contrarian | a belief worth challenging | "What Everyone Gets Backwards About X" |
| how-to | a finishable procedure | "How to Get X Right, Step by Step" |
| number | quantified scope | "7 X Lessons I Wish I Had Learned Earlier" |
| comparison | X vs Y, before vs after | "X, Before and After: What Actually Changed" |
| story | a person or turning point | "I Ignored X for a Year. Then This Happened" |
| stakes | what ignoring it costs | "Why X Matters More Than It Looks" |
| checklist | scannable checks | "A 5-Minute X Checklist Before You Publish" |
| question | one sharp unknown | "Is Your X Working Against You?" |
| timeframe | a window of time | "X in 2026: What to Do Differently This Year" |

## Rules

- **One headline per angle.** Two headlines sharing an angle means one slot wasted.
- **At most one question** per batch. A wall of questions reads as uncertainty.
- **Never invent proof.** No statistics, results, quotes, or timeframes the
  content does not support. If the brief has a real number, prefer it.
- **No undeliverable clickbait.** Every headline must be a promise the piece
  can honestly keep.
- **Concrete over clever.** Specific nouns and verbs; cut hype adjectives
  ("ultimate", "insane", "game-changing", "secret").
- **Match the platform.** Video titles carry the hook early; newsletter
  subject lines stay short; search titles keep the keyword phrase intact.
- **Respect the user's language.** Generate in the language of the brief
  unless asked otherwise; keep angle labels in English for scannability.

## Output format

```text
1. [mistake] The Grocery Mistake That Quietly Costs Busy Parents the Most
   Names a loss the reader may already suspect.
2. [contrarian] You Don't Need Coupons. You Need a Shorter List
   ...
Recommendation: #1 — clearest stake, fully deliverable by the draft.
```

## Anti-patterns

- Ten rewordings of one idea presented as "options".
- Every headline a question, or every headline a numbered list.
- Curiosity gaps that hide the topic entirely ("You Won't Believe This").
- Borrowing a viral headline's skeleton when its promise does not fit the piece.
