# titleforge

**Angle-first headline generator for creators.** Pick the angle first — the angle *is* the headline.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](cli.py)
[![Zero dependencies](https://img.shields.io/badge/dependencies-zero-green.svg)](cli.py)

Most headline tools rephrase the same idea ten ways. titleforge works the other way around: it first spreads your topic across distinct **angles** — mistake, contrarian, how-to, number, comparison, story, stakes, checklist, question, timeframe — then writes one headline per angle. You get ten genuinely different doors into the same piece, not ten coats of paint on one door.

## Demo

Input:

```text
topic:    saving money on groceries
audience: busy parents
platform: newsletter
```

Output (abridged):

```text
1. [mistake]     The Grocery Mistake That Quietly Costs Busy Parents the Most
2. [contrarian]  You Don't Need Coupons. You Need a Shorter List
3. [how-to]      How to Plan a Week of Dinners in 15 Minutes
4. [number]      7 Grocery Lessons I Wish I Had Learned Earlier
5. [comparison]  Store Brand vs Name Brand: What Actually Changed on Our Bill
6. [story]       I Ignored the Receipt for a Month. Then I Added It Up
7. [stakes]      Why the Weekly Shop Matters More Than the Big Purchases
8. [checklist]   A 5-Minute Grocery Checklist Before You Leave the House
9. [question]    Is Your Shopping List Working Against You?
10. [timeframe]  Grocery Saving in 2026: What to Do Differently This Year
```

Note what is *not* there: ten questions, ten listicles, invented statistics, or promises the article cannot keep.

## Quick start

No dependencies. Python 3.9+ and your own API key (any OpenAI-compatible endpoint).

```bash
git clone https://github.com/yunkuaichuang/titleforge.git
```

```bash
cd titleforge
```

Try it first with no key and no network — the offline template demo:

```bash
python3 cli.py "saving money on groceries" --offline
```

Then run it for real with your own key:

```bash
export TITLEFORGE_API_KEY=sk-your-own-key
```

```bash
python3 cli.py "saving money on groceries" --audience "busy parents" --platform newsletter --count 10
```

Useful options:

```bash
python3 cli.py --input examples/sample-brief.txt --format json --output titles.json
```

```bash
python3 cli.py "your topic" --dry-run   # print the exact prompt, send nothing
```

Configuration is environment-only (see [.env.example](.env.example) for the variable names; never commit a real key):

| Variable | Default | Meaning |
|---|---|---|
| `TITLEFORGE_API_KEY` | — (required for LLM mode) | Your API key |
| `TITLEFORGE_BASE_URL` | `https://api.openai.com/v1` | Any OpenAI-compatible base URL |
| `TITLEFORGE_MODEL` | `gpt-4o-mini` | Model name at that endpoint |

## Method

1. **Angle before wording.** Decide *from where* the headline looks at the topic before polishing a single word. A strong angle survives mediocre wording; polished wording cannot save a flat angle.
2. **One headline per angle.** Ten headlines, ten angles. If two headlines share an angle, one of them is wasted.
3. **Questions are seasoning, not the meal.** At most one question headline per batch. A wall of questions reads as uncertainty, not curiosity.
4. **Concrete beats clever.** Specific nouns, verbs, numbers, and timeframes outperform hype adjectives ("ultimate", "insane", "game-changing").
5. **Never invent the proof.** No statistics, results, or quotes the content does not actually contain. The headline is a promise; the piece must be able to keep it.
6. **Name the reader's stake.** The best angles make clear what changes for the reader — money, time, status, risk — without exaggerating it.
7. **Score, then choose.** Rate finalists on clarity, curiosity, credibility, and fit for the platform. Pick the headline that wins on all four, not the one that shouts loudest. See [prompts/scoring-rubric.md](prompts/scoring-rubric.md).

Full write-up: [docs/method.md](docs/method.md). Prompt templates: [prompts/](prompts/). Worked examples: [examples/](examples/).

## Use as an Agent Skill

[SKILL.md](SKILL.md) is a self-contained skill file. Drop it into your agent's skills directory (or paste it into the system prompt) and the agent will generate headlines angle-first, with the same rules the CLI uses.

## More creator tools

- [titleforge](https://github.com/yunkuaichuang/titleforge) — angle-first headline generator (this repo)
- [de-ai-tone](https://github.com/yunkuaichuang/de-ai-tone) — rewrite AI drafts into natural human voice, meaning preserved
- [benchmark-teardown](https://github.com/yunkuaichuang/benchmark-teardown) — teardown viral posts and accounts into reusable structure

## Hosted version

Want this inside a full creator workbench — topics, angles, drafts, and review in one flow, with your accounts and history kept together? Try the hosted workbench at [yunkuaichuang.com](https://yunkuaichuang.com?utm_source=github&utm_medium=readme&utm_campaign=titleforge).

## Contributing

Issues and pull requests welcome — new angles, better templates, and examples in more languages especially. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)

---

## 中文说明

**titleforge 是一个「角度即标题」的标题生成工具。** 先选角度，再写标题：同一个话题，从失误、反常识、方法、数字、对比、故事、利害、清单、提问、时间窗口十个角度各写一条，得到的是十扇真正不同的门，而不是同一句话的十种说法。

快速上手（零依赖，Python 3.9+，自带 API key）：

```bash
python3 cli.py "家庭记账" --offline
```

离线模式不需要 key、不联网，用模板演示角度分布。正式使用时把自己的 key 放进环境变量 `TITLEFORGE_API_KEY`（变量名见 [.env.example](.env.example)，切勿把真实 key 提交进仓库），再运行同一条命令去掉 `--offline` 即可。`--audience` 指定读者，`--platform` 指定发布平台，`--count` 控制条数，`--format json` 输出 JSON，`--dry-run` 只打印将要发送的提示词。

方法要点：角度先于措辞；一条标题一个角度；问句最多一条；具体胜过噱头；不编造数据与结果；写清与读者的利害关系；最后按清晰度、好奇心、可信度、平台适配四项打分再选。完整方法见 [docs/method.md](docs/method.md)，可直接给 Agent 加载的技能说明见 [SKILL.md](SKILL.md)，示例见 [examples/](examples/)。

姊妹项目：[de-ai-tone](https://github.com/yunkuaichuang/de-ai-tone)（去 AI 味）、[benchmark-teardown](https://github.com/yunkuaichuang/benchmark-teardown)（对标拆解）。

想在完整创作工作台里使用——话题、角度、稿件、复盘一条流水线，账号与历史统一管理——可访问托管版：[yunkuaichuang.com](https://yunkuaichuang.com?utm_source=github&utm_medium=readme&utm_campaign=titleforge)。许可证：[MIT](LICENSE)。
