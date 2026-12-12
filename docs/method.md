# The Angle-First Method

*Why most headline batches are useless, and how to generate options that
actually differ.*

## The problem: ten costumes, one idea

Ask a person — or a language model — for "ten headline options" and you
usually get one idea wearing ten costumes:

```text
How to Grow Your Newsletter
Newsletter Growth Tips
Grow Your Newsletter Fast
The Ultimate Newsletter Growth Guide
...
```

These are not options. They make the same promise, from the same
viewpoint, to the same reader. Choosing among them is choosing fonts.
The failure is not at the wording layer; it is one layer up, at the
**angle** layer. Nobody decided *from where* each headline looks at the
topic, so every headline looks from the same place: the topic itself.

## The fix: angle first, wording second

An angle is a viewpoint with a stake. "Saving money on groceries" is a
topic. "The grocery mistake that quietly costs busy parents the most" is
an angle — the mistake viewpoint — plus wording. Change the angle and
the headline changes its whole job:

- **Mistake** warns. **Contrarian** argues. **How-to** instructs.
- **Number** quantifies. **Comparison** adjudicates. **Story** witnesses.
- **Stakes** warns of cost. **Checklist** equips. **Question** provokes.
- **Timeframe** situates.

Generate one headline per angle and the batch becomes a real decision:
which door do you want readers to walk through? That is a strategy
question, and it is the question worth a creator's time. Wording polish
comes after, on the winning angle only — five variants of the chosen
door, not fifty doors nobody chose.

## Rule 1: One headline per angle

If two headlines in a batch share an angle, one slot is wasted. Label
every headline with its angle while generating; the label is what makes
duplication visible. A batch of six honest angles beats ten padded ones:
when an angle has no supporting material in the piece, drop it. Do not
fill it with invented claims.

## Rule 2: Questions are seasoning

A question headline opens a gap the reader wants closed — powerful,
once. A batch full of questions ("Want more subscribers?" "Struggling
with growth?" "Ready to level up?") reads as uncertainty, and each
question cheapens the next. Cap it: **at most one question per batch**,
and make it sharp enough that the piece can answer it.

## Rule 3: Never invent the proof

The fastest way to a strong headline is a number: "5 swaps", "52 weeks",
"12 minutes". It is also the fastest way to lie. Numbers, results,
quotes, and timeframes in a headline must exist in the piece. If the
draft has no data, the number angle quantifies scope instead — steps,
minutes, checks — which the piece controls. A headline is a promise;
credibility is a gate, not a trade-off against curiosity.

## Rule 4: Concrete beats clever

Specific nouns and verbs outperform hype adjectives. "Ultimate",
"insane", "game-changing", and "secret" promise intensity without
information, and readers have learned to discount them. Compare:

- Weak: "The Ultimate Guide to Grocery Saving Secrets"
- Strong: "5 Grocery Swaps That Survived Three Months of Receipts"

The strong version is longer, plainer, and far more clickable — because
it contains evidence.

## Rule 5: Name the reader's stake

Every angle should make clear what changes for the reader: money, time,
risk, status, effort. "Why the weekly shop matters more than the big
purchases" works because it reprices something the reader already does.
If you cannot state the stake in one line, the angle is decoration.

## Rule 6: Match the platform, then score

Platforms read headlines differently. Video titles carry the hook in
the first words and state constraints (length, level, equipment).
Newsletter subject lines compete in an inbox and stay short. Search
titles keep the keyword phrase intact and earn the click with the
angle around it.

Score finalists 1–5 on **clarity** (topic obvious in two seconds),
**curiosity** (a gap worth closing), **credibility** (the piece can
deliver, fully), and **platform fit**. Credibility below 3 disqualifies
regardless of total. The rubric prompt is in
[`prompts/scoring-rubric.md`](../prompts/scoring-rubric.md).

## A worked pass

Topic: *growing a small newsletter*. Facts available: one year, weekly
recommendation swaps with similar writers, growth from friends-and-family
to a few hundred subscribers.

Angle spread, one headline each: mistake ("The Newsletter Mistake I
Made for Six Months"), contrarian ("You Don't Need a Bigger Audience.
You Need One Swap Partner"), how-to ("How to Set Up a Weekly
Recommendation Swap, Step by Step"), number ("52 Swaps Later…"),
comparison ("Posting More vs Swapping Weekly…"), story ("One Email From
a Stranger Doubled My Subscribers" — only if true), stakes ("Why Small
Newsletters Die Quietly in Month Three"), checklist ("A Pre-Send
Checklist for Recommendation Swaps"), question ("Who Recommends You
When You're Not in the Room?"), timeframe ("Year One of a Small
Newsletter: What I'd Repeat").

Notice what the method forced: the actual mechanism — the swap — appears
in half the headlines, because angles demand material and the swap is
the material. Topic-first generation hides your best asset; angle-first
generation surfaces it.

## Using the method

- With an LLM: [`prompts/angle-discovery.md`](../prompts/angle-discovery.md)
  then [`prompts/title-generation.md`](../prompts/title-generation.md),
  then score with the rubric.
- As an agent skill: load [`SKILL.md`](../SKILL.md).
- From the terminal: `python3 cli.py "your topic" --offline` for a
  no-key template demo, or set `TITLEFORGE_API_KEY` and run it for real.

The method is deliberately small: ten angles, six rules, one scoring
pass. It fits on an index card, and it turns headline generation from
rewording into deciding.
