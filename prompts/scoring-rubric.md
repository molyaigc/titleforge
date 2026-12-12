# Prompt: Scoring Rubric

Score finalists before choosing. The loudest headline is rarely the best one.

```text
Score each headline 1-5 on four axes. Be strict; 5 is rare.

- Clarity: can a reader tell what the piece is about in 2 seconds?
- Curiosity: does it open a gap the reader wants closed?
- Credibility: can the piece fully deliver this promise, with the
  facts given? Any invented number or exaggeration caps this at 2.
- Platform fit: length, keyword placement, and tone for {{platform}}.

Headlines:
{{headlines}}

Facts the piece proves:
{{facts}}

Return a table: headline | clarity | curiosity | credibility |
platform fit | total | one-line verdict.
Then recommend one headline and name the runner-up.
```

How to read the scores:

- **Credibility is a gate, not a trade-off.** A headline scoring 2 or below
  on credibility is out, whatever its total.
- **Clarity + curiosity is the engine.** High curiosity with low clarity is
  clickbait; high clarity with no curiosity is a table of contents.
- **Platform fit breaks ties.** The same headline can win on a newsletter
  and lose on search.
