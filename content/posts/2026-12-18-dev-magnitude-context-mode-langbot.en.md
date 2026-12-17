---
title: "Big models on a MacBook, and less waste in your agent's context"
seoTitle: "Magnitude, Context Mode, LangBot: Install, License | GitHub Trending"
date: 2026-12-18T03:06:47+09:00
slug: "dev-magnitude-context-mode-langbot"
summary: "Three repositories from this week's GitHub trending list: Magnitude runs large models on ordinary PCs, Context Mode cuts coding-agent context waste, and LangBot plugs AI agents into chat apps. Licenses, install commands and what to check first."
tags: ["GitHub"]
categories: ["Dev Picks"]
cover:
  image: "/images/posts/dev-magnitude-context-mode-langbot.en.png"
  alt: "Cover card: Magnitude 21,646 stars, Context Mode 42,071 stars, LangBot 25,551 stars"
  relative: false
draft: true
---

The usual rule says a model bigger than your GPU memory is off the table. One repository on this week's GitHub trending list tries to break that rule. Two others tackle the other end of agent work: a tool that shrinks what a coding agent keeps in context, and a platform that puts agents inside messaging apps.

Star counts and weekly gains below come from the [GitHub weekly trending page](https://github.com/trending?since=weekly) as seen on December 18, 2026.

| Repository | Stars | Gained this week | License | Language |
|---|---|---|---|---|
| magnitudedev/magnitude | 21,646 | 6,972 | Apache-2.0 | Rust |
| mksglu/context-mode | 42,071 | 6,499 | Elastic License 2.0 (source-available, restricted uses) | JavaScript |
| langbot-app/LangBot | 25,551 | 5,035 | Apache-2.0 | Python |

Sources: [GitHub Trending (weekly)](https://github.com/trending?since=weekly), [magnitude](https://github.com/magnitudedev/magnitude), [context-mode](https://github.com/mksglu/context-mode), [LangBot](https://github.com/langbot-app/LangBot)

> **Not confirmed:** LangBot's latest release tag and date. The Releases section on its repository page was empty when we looked.

## Magnitude: split a model across GPU, RAM and SSD

[Magnitude](https://github.com/magnitudedev/magnitude) is an inference engine for running large open-weight models on ordinary Macs and PCs. Its README points out that most large models are sparse mixture-of-experts, so only a small share of the weights is active per token. Magnitude spreads the model over GPU memory, system RAM and SSD, prefetches the parts it expects to need, and tunes kernels to the local chip. It can also connect to agents such as Pi, OpenCode, Codex and Claude Code.

The latest release is `@magnitudedev/cli@0.3.37` (published December 17, 2026). It enforces VRAM reserve limits during memory admission and fixes streamed MoE models, prefix-cache errors and Linux/CUDA memory handling. The README also notes an in-app update bug in desktop versions 0.3.21 and 0.3.22, so check the CLI version you run.

```bash
curl -fsSL https://magnitude.dev/install.sh | sh     # macOS / Linux
irm https://magnitude.dev/install.ps1 | iex          # Windows PowerShell
```

Per the README these install only the CLI for server setups; desktop installers are separate. Both pipe a script straight into a shell, so read the script before running it on a server.

Hardware can be Apple Silicon, NVIDIA, AMD, Intel GPUs or CPU only, but **VRAM must hold at least the active experts**. More VRAM and RAM for expert caching, and a faster SSD (the README cites PCIe 5.0), mean faster runs. We found no token-per-second figures, so we don't rate its speed.

Good fit: developers who want to try large MoE models locally and are short on GPU memory.

## Context Mode: keep tool output out of the context window

[Context Mode](https://github.com/mksglu/context-mode) goes after a familiar coding-agent problem: every file read, command output and fetched page lands in the context window. According to the README, it runs that work in a local sandbox, stores the full output in a SQLite FTS5 index on your machine, and returns only the part the agent asks for. It supports about 11 agents, including Claude Code, Codex, Gemini CLI and OpenCode.

The latest release is v2.2.21 (published December 16), with fixes to hooks, setup and doctor output, and to search, recall and purge. It requires Node 24.15.0 or later, plus Git for Windows on Windows.

```bash
# Claude Code
claude plugin marketplace add mksglu/context-mode
claude plugin install context-mode@context-mode

# Other agents (npm route)
npm i -g context-mode
context-mode setup
```

The README's benchmarks are **the author's own measurements**. Across 36 rows with 10 KB or more of raw output, the median reply is 99.4% smaller than the raw output, and one debugging session shrank from 281,261 B to 3,266 B (measured 2026-11-01 on macOS arm64). We found no independent verification. The license is Elastic License 2.0: you may use, copy, change and share the code, but three uses are restricted, including offering it as a hosted service, so read the terms before putting it in a company product. The README also describes a paid gateway, which is separate from the free plugin.

Good fit: coding-agent users whose long sessions run out of context first.

## LangBot: put an agent inside your team chat

[LangBot](https://github.com/langbot-app/LangBot) connects AI models and agents to messaging platforms such as Discord, Telegram, Slack, Lark, DingTalk, WeCom and QQ. The README lists community Q&A, internal document search and alert forwarding as typical uses. It works with cloud models, local models through Ollama and LM Studio, and existing tools such as Dify, Coze and n8n, and you manage bots from a web dashboard instead of config files.

```bash
curl -fsSL https://langbot.app/install.sh | bash          # macOS / Linux
irm https://langbot.app/install.ps1 | iex                 # Windows PowerShell

# Docker Compose
git clone https://github.com/langbot-app/LangBot
cd LangBot/docker
docker compose --profile default up -d
```

After the one-line install, open `http://localhost:5300`; update with `lbctl upgrade`. The platform list and performance are the README's own description, and we found nothing independent to check them against.

Good fit: operators who want an internal bot in a team messenger quickly.

## What separates the three is where they run

Magnitude is about the machine that runs the model, Context Mode about the agent's working memory, LangBot about the window where users meet the agent. Install commands are short in all three, but the licenses split two Apache-2.0 and one Elastic License 2.0, and we could not confirm a release tag for LangBot. Check the license terms and pick a version to pin before you adopt any of them.
