# hashtagforge

**Title + hashtag sets matched to platform, not keyword stuffing.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](cli.py)
[![Zero dependencies](https://img.shields.io/badge/dependencies-zero-green.svg)](cli.py)

hashtagforge pairs one honest title with a small, layered tag set — broad, niche, and intent tags — sized for the platform instead of pasting thirty tags everywhere.

## Demo

Input:

```text
title draft: "I tracked my grocery spending for a month"
platform: xiaohongshu
```

Output (abridged):

```text
Title: ...
Broad: #personalfinance
Niche: #grocerybudget
Intent: #savemoneytips
```

## Quick start

No dependencies. Python 3.9+ and your own API key (any OpenAI-compatible endpoint).

```bash
git clone https://github.com/yunkuaichuang/hashtagforge.git
```

```bash
cd hashtagforge
```

Offline demo, no key, no network:

```bash
python3 cli.py --input examples/sample.txt --offline
```

Real run with your own key:

```bash
export HASHTAGFORGE_API_KEY=your-key-here
```

```bash
python3 cli.py --input examples/sample.txt
```

```bash
python3 cli.py --input examples/sample.txt --dry-run
```

Configuration is environment-only (see [.env.example](.env.example); never commit a real key): `HASHTAGFORGE_API_KEY`, `HASHTAGFORGE_BASE_URL` (default `https://api.openai.com/v1`), `HASHTAGFORGE_MODEL` (default `gpt-4o-mini`).

## Method

1. **Title promises, tags route.** Title promises, tags route.
2. **Three layers: broad, niche, intent.** Three layers: broad, niche, intent.
3. **Fewer, exact tags beat many vague ones.** Fewer, exact tags beat many vague ones.
4. **No tag the content cannot cash.** No tag the content cannot cash.
5. **Match count to platform norms.** Match count to platform norms.
6. **Rotate niche tags; keep broad stable.** Rotate niche tags; keep broad stable.

Full write-up: [docs/method.md](docs/method.md). Templates: [prompts/](prompts/). Examples: [examples/](examples/).

## Use as an Agent Skill

[SKILL.md](SKILL.md) is self-contained. Drop it into your agent's skills directory or paste it into the system prompt.

## More creator tools

- [titleforge](https://github.com/yunkuaichuang/titleforge) — angle-first headline generator
- [de-ai-tone](https://github.com/yunkuaichuang/de-ai-tone) — rewrite AI drafts into natural human voice
- [benchmark-teardown](https://github.com/yunkuaichuang/benchmark-teardown) — teardown viral posts into reusable structure
- [outlineforge](https://github.com/yunkuaichuang/outlineforge) — Structure-first outline builder for creators and writers.
- [tldrforge](https://github.com/yunkuaichuang/tldrforge) — Faithful summaries that keep the numbers, names, and caveats.
- [topicsieve](https://github.com/yunkuaichuang/topicsieve) — Score a pile of topic ideas down to the few worth writing.

## Hosted version

Want this inside a full creator workbench — topics, angles, drafts, and review in one flow, with your accounts, data, and history kept together? Try the hosted workbench at [yunkuaichuang.com](https://yunkuaichuang.com?utm_source=github&utm_medium=readme&utm_campaign=hashtagforge).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)

---

## 中文说明

**hashtagforge（标题标签）**：标题负责承诺、标签负责分发，宽泛/细分/意图三层配比，按平台定数量，不堆词。

快速上手（零依赖，Python 3.9+，自带 API key）：先跑离线演示 `python3 cli.py --input examples/sample.txt --offline`，正式使用把自己的 key 放进环境变量 `HASHTAGFORGE_API_KEY` 再去掉 `--offline`。`--dry-run` 只打印提示词，`--format json` 输出 JSON。

想在完整创作工作台里使用——话题、角度、稿件、复盘一条流水线，账号、数据与历史统一管理——可访问托管版：[yunkuaichuang.com](https://yunkuaichuang.com?utm_source=github&utm_medium=readme&utm_campaign=hashtagforge)。许可证：[MIT](LICENSE)。
