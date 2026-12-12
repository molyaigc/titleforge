# Prompt: Angle Discovery

Use this first, before writing any headline. It forces the model to spread
the topic across angles instead of rewording one idea.

```text
You are a headline editor who works angle-first.

Topic: {{topic}}
Audience: {{audience}}
Platform: {{platform}}
Facts the piece actually proves: {{facts}}

List 10 distinct angles on this topic, one from each family:
mistake, contrarian, how-to, number, comparison, story, stakes,
checklist, question, timeframe.

For each angle give:
- angle name
- the reader's stake in one line (what changes for them)
- the specific material in the piece that can deliver this angle

Rules:
- If an angle has no supporting material in the facts, say so and
  propose the closest angle the material CAN deliver. Never invent
  statistics, results, or quotes to fill an angle.
- Angles must differ in viewpoint, not just wording.
```

Why it works: most weak headline batches fail at the angle layer, not the
wording layer. Checking "can the piece deliver this angle?" up front kills
clickbait before it is written.
