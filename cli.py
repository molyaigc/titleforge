#!/usr/bin/env python3
"""titleforge - angle-first headline generator for creators.

Zero dependencies (Python 3.9+ standard library only).

Two modes:
  * Offline demo (--offline): deterministic template angles, no key, no network.
  * LLM mode (default): calls any OpenAI-compatible chat endpoint with YOUR key,
    read from environment variables only:

        TITLEFORGE_API_KEY   required for LLM mode
        TITLEFORGE_BASE_URL  default https://api.openai.com/v1
        TITLEFORGE_MODEL     default gpt-4o-mini

The key is never read from a file, never printed, and never sent anywhere
except the base URL you configure.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

DEFAULT_BASE_URL = "https://api.openai.com/v1"
DEFAULT_MODEL = "gpt-4o-mini"

ANGLES = [
    ("mistake", "The mistake angle: name a costly error the reader may be making"),
    ("contrarian", "The contrarian angle: challenge a widely repeated belief"),
    ("how-to", "The how-to angle: promise a concrete, finishable procedure"),
    ("number", "The number angle: quantify scope, steps, or time"),
    ("comparison", "The comparison angle: X vs Y, or before vs after"),
    ("story", "The story angle: a specific person, moment, or turning point"),
    ("stakes", "The stakes angle: what changes if the reader ignores this"),
    ("checklist", "The checklist angle: a scannable set of checks"),
    ("question", "The question angle: one sharp question (use sparingly)"),
    ("timeframe", "The timeframe angle: anchor the topic to a window of time"),
]

OFFLINE_TEMPLATES = [
    ("mistake", "The {topic} Mistake That Quietly Costs You the Most"),
    ("contrarian", "{Topic}: What Everyone Gets Backwards"),
    ("how-to", "How to Get {topic} Right, Step by Step"),
    ("number", "7 {topic} Lessons I Wish I Had Learned Earlier"),
    ("comparison", "{Topic}, Before and After: What Actually Changed"),
    ("story", "I Ignored {topic} for a Year. Then This Happened"),
    ("stakes", "Why {topic} Matters More Than It Looks"),
    ("checklist", "A 5-Minute {topic} Checklist Before You Publish"),
    ("question", "Is Your {topic} Working Against You?"),
    ("timeframe", "{Topic} in 2026: What to Do Differently This Year"),
    ("mistake", "Stop Doing {topic} the Hard Way"),
    ("how-to", "A Beginner's Field Guide to {topic}"),
    ("number", "3 {topic} Numbers Worth Checking Every Week"),
    ("contrarian", "You Don't Need More {topic}. You Need a Better Angle"),
    ("story", "The Week {topic} Finally Clicked for Me"),
]


def build_prompt(topic: str, audience: str, platform: str, count: int) -> str:
    angle_list = "\n".join(f"- {name}: {desc}" for name, desc in ANGLES)
    return (
        "You are a headline editor. Work angle-first: first pick distinct "
        "angles, then write one headline per angle. The angle is the headline.\n\n"
        f"Topic: {topic}\n"
        f"Audience: {audience or 'general readers'}\n"
        f"Platform: {platform or 'general'}\n"
        f"Count: {count}\n\n"
        f"Angle menu:\n{angle_list}\n\n"
        "Rules:\n"
        "- Every headline must use a different angle; label each with its angle.\n"
        "- At most one headline may be a question.\n"
        "- No invented statistics, quotes, or results the topic does not support.\n"
        "- No clickbait that the content could not honestly deliver.\n"
        "- Prefer concrete nouns and verbs over hype adjectives.\n\n"
        "Reply with a JSON array only, each item: "
        '{"angle": "...", "title": "...", "why": "one short line"}'
    )


def offline_titles(topic: str, count: int) -> list[dict]:
    # Templates need a short noun phrase; a long brief is cut to its first
    # clause so the demo stays readable. LLM mode uses the full brief.
    clean = " ".join(topic.strip().split())
    for sep in (":", "：", ",", "，", ".", "。"):
        if sep in clean:
            clean = clean.split(sep, 1)[0].strip()
            break
    if len(clean) > 60:
        clean = clean[:60].rsplit(" ", 1)[0].strip()
    titled = clean[:1].upper() + clean[1:] if clean else clean
    results, seen = [], set()
    for angle, template in OFFLINE_TEMPLATES:
        title = template.format(topic=clean, Topic=titled)
        if title.lower() in seen:
            continue
        seen.add(title.lower())
        results.append(
            {"angle": angle, "title": title,
             "why": "Offline template demo - replace with LLM output for real use."}
        )
        if len(results) >= count:
            break
    return results


def llm_titles(topic: str, audience: str, platform: str, count: int) -> list[dict]:
    api_key = os.environ.get("TITLEFORGE_API_KEY", "").strip()
    if not api_key:
        raise SystemExit(
            "error: TITLEFORGE_API_KEY is not set.\n"
            "Set your own key first, e.g.:\n"
            "  export TITLEFORGE_API_KEY=sk-...\n"
            "Or run the no-key demo:  python3 cli.py \"your topic\" --offline"
        )
    base_url = os.environ.get("TITLEFORGE_BASE_URL", DEFAULT_BASE_URL).rstrip("/")
    model = os.environ.get("TITLEFORGE_MODEL", DEFAULT_MODEL)
    payload = json.dumps({
        "model": model,
        "messages": [
            {"role": "system", "content": "You output JSON only."},
            {"role": "user", "content": build_prompt(topic, audience, platform, count)},
        ],
        "temperature": 0.8,
    }).encode("utf-8")
    request = urllib.request.Request(
        f"{base_url}/chat/completions",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            body = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:300]
        raise SystemExit(f"error: API returned HTTP {exc.code}: {detail}")
    except urllib.error.URLError as exc:
        raise SystemExit(f"error: could not reach {base_url}: {exc.reason}")
    try:
        content = body["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError, TypeError):
        raise SystemExit("error: unexpected API response shape (no choices[0].message.content)")
    if content.startswith("```"):
        content = content.strip("`")
        content = content[4:] if content.lower().startswith("json") else content
    try:
        items = json.loads(content)
    except json.JSONDecodeError:
        raise SystemExit("error: model did not return valid JSON; try again or another model")
    if not isinstance(items, list) or not items:
        raise SystemExit("error: model returned no titles")
    cleaned = []
    for item in items:
        if isinstance(item, dict) and str(item.get("title", "")).strip():
            cleaned.append({
                "angle": str(item.get("angle", "")).strip() or "unspecified",
                "title": str(item["title"]).strip(),
                "why": str(item.get("why", "")).strip(),
            })
    if not cleaned:
        raise SystemExit("error: model returned no usable titles")
    return cleaned[:count]


def render(items: list[dict], fmt: str) -> str:
    if fmt == "json":
        return json.dumps(items, ensure_ascii=False, indent=2) + "\n"
    lines = []
    for i, item in enumerate(items, 1):
        lines.append(f"{i}. [{item['angle']}] {item['title']}")
        if item["why"]:
            lines.append(f"   {item['why']}")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="titleforge",
        description="Angle-first headline generator. Bring your own API key "
                    "(TITLEFORGE_API_KEY) or use --offline for a no-key demo.",
    )
    parser.add_argument("topic", nargs="?", help="topic or working title")
    parser.add_argument("--input", metavar="FILE",
                        help="read the topic/brief from a UTF-8 text file")
    parser.add_argument("--audience", default="", help="who this is for")
    parser.add_argument("--platform", default="",
                        help="where it will be published (blog, video, newsletter...)")
    parser.add_argument("--count", type=int, default=10,
                        help="how many headlines (1-15, default 10)")
    parser.add_argument("--format", choices=["md", "json"], default="md")
    parser.add_argument("--output", metavar="FILE", help="write result to FILE")
    parser.add_argument("--offline", action="store_true",
                        help="template demo: no key, no network")
    parser.add_argument("--dry-run", action="store_true",
                        help="print the prompt that would be sent, then exit")
    args = parser.parse_args(argv)

    if not 1 <= args.count <= 15:
        parser.error("--count must be between 1 and 15")

    topic = (args.topic or "").strip()
    if args.input:
        try:
            with open(args.input, encoding="utf-8") as fh:
                topic = fh.read().strip()
        except OSError as exc:
            print(f"error: cannot read --input file: {exc}", file=sys.stderr)
            return 2
    if not topic:
        parser.error("give a topic argument or --input FILE with non-empty content")

    if args.dry_run:
        print(build_prompt(topic, args.audience, args.platform, args.count))
        return 0

    if args.offline:
        items = offline_titles(topic, args.count)
    else:
        items = llm_titles(topic, args.audience, args.platform, args.count)

    output = render(items, args.format)
    if args.output:
        try:
            with open(args.output, "w", encoding="utf-8") as fh:
                fh.write(output)
        except OSError as exc:
            print(f"error: cannot write --output file: {exc}", file=sys.stderr)
            return 2
        print(f"wrote {len(items)} titles to {args.output}", file=sys.stderr)
    else:
        sys.stdout.write(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
