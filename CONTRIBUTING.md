# Contributing to titleforge

Thanks for helping creators write better headlines. Small, focused
contributions are the easiest to merge.

## Good first contributions

- **New angles** — a viewpoint family the current ten miss, with two
  example headlines and a note on what material delivers it.
- **Examples in more languages** — invented briefs only, please; no real
  user content, no copied viral headlines.
- **Offline templates** — new entries for `OFFLINE_TEMPLATES` in `cli.py`,
  keeping the one-question-per-batch rule intact.
- **Platform notes** — length/keyword conventions for a platform, added
  to `docs/method.md` with a source or clear "observed" label.

## Ground rules

1. **No invented proof in examples.** Numbers in example headlines must
   be supported by the invented brief, exactly as the method requires.
2. **Zero dependencies.** `cli.py` stays Python 3.9+ standard library
   only. Keys come from environment variables, never from files, and are
   never printed.
3. **Keep the batch honest.** Changes to prompts or templates must keep:
   one headline per angle, at most one question per batch, no
   undeliverable clickbait.
4. **Test what you touch.** At minimum:

   ```bash
   python3 -m py_compile cli.py
   ```

   ```bash
   python3 cli.py "saving money on groceries" --offline
   ```

   ```bash
   python3 cli.py --input examples/sample-brief.txt --offline --format json
   ```

## Pull requests

- One topic per PR; describe the angle or behaviour you changed and why.
- If you change prompt wording, show a before/after batch for the same
  brief so reviewers can judge the difference.
- Documentation fixes need no issue first. Larger method changes: open
  an issue to discuss before writing code.

## License

By contributing, you agree your contribution is licensed under the
[MIT License](LICENSE).
