---
title: "A 36 MiB Korean Recognizer, a 7.58 GiB Omni Model, a 4B That Loops"
seoTitle: "TinyASR, MiniCPM-o 5.5 and Dory2.0-4B: How to Run Them | Hugging Face Trending On-Device"
date: 2027-01-01T03:06:05+09:00
slug: "dev-tinyasr-minicpm-o-dory2"
summary: "From Hugging Face trending: Telegram's on-device speech recognizer TinyASR, the 35B-A3B full-duplex omni model MiniCPM-o 5.5, and NVIDIA's Dory2.0-4B, which reruns the same weights 1 to 4 times. Licenses, sizes, run commands and what to check before edge deployment."
tags: ["Hugging Face"]
categories: ["Dev Picks"]
cover:
  image: "/images/posts/dev-tinyasr-minicpm-o-dory2.en.png"
  alt: "Cover card: TinyASR Korean pack 36.0 MiB, MiniCPM-o 5.5 on-device memory 7.58 GiB, Dory2.0-4B AIME25 94.6 at four loops"
  relative: false
draft: true
---

Is a speech recognizer that fits in 36 MiB small enough to ship inside an app? On January 1, 2027 (KST), the [Hugging Face trending page](https://huggingface.co/models?sort=trending) shows three different ways of making a model fit: shrink the download (TinyASR), shrink the memory (MiniCPM-o 5.5), or reuse the same weights for more compute (Dory2.0-4B). Sizes, licenses and numbers below come from each model card.

## TinyASR: a 36.0 MiB Korean pack

- Model card: [TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR) (code: [dkaraush/tinyasr](https://github.com/dkaraush/tinyasr))
- Apache 2.0, released 2026-12-17, INT4 Zipformer, 75 languages

Each language pack is about 30–38 MiB gzipped, and the card puts runtime memory at roughly 100 MiB. It includes streaming recognition, a full-context second pass, punctuation, word timestamps, Silero VAD and a 78-language spoken-language identifier (`tinylid`). It is a Rust library with a C API and a WebAssembly build.

| Item | Value (per the card) |
|---|---|
| Korean pack size | 36.0 MiB |
| FLEURS Korean | 5.5 (MLKit 8.2, Apple Speech 5.3, Apple Dict 8.5) |
| Common Voice 17 Korean | 5.1 (MLKit 11.9, Apple Speech 6.4, Apple Dict 15.9) |
| Speed (full-context second pass, beam=4) | about 39x realtime on Galaxy Z Fold7, about 120x on Apple M5 Pro, 4 threads |

Sources: [TinyASR model card](https://huggingface.co/TelegramMessenger/TinyASR)

> **Not yet disclosed:** measured speed on boards such as Raspberry Pi 5 or Jetson. The card's speeds are for a phone and a Mac. The Korean cells show a single number, so the card alone does not say whether it is WER or CER.

In Korean, Apple Speech is slightly ahead on FLEURS (5.3), while TinyASR's 5.1 on Common Voice beats Apple Speech's 6.4. Neither side wins across the board. Build steps from the card:

```bash
git clone https://github.com/dkaraush/tinyasr.git
cd tinyasr
cargo build --release --features c-api
# library: target/release/libtinyasr.a, headers: include/tinyasr.h, include/tinylid.h

# download a single model (the card's example is the en-ru-uk pack)
hf download TelegramMessenger/TinyASR models/en-ru-uk.tzf.gz --local-dir .
```

The card's example does not name the Korean pack file, so check the repository's `models/` listing.

## MiniCPM-o 5.5: 35B-A3B in 7.58 GiB

- Model card: [openbmb/MiniCPM-o-5_5](https://huggingface.co/openbmb/MiniCPM-o-5_5), GGUF: [openbmb/MiniCPM-o-5_5-gguf](https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf)
- Apache 2.0, 35B-A3B MoE, released 2026-12-28, English and Chinese

A full-duplex omni agent: it keeps taking video and audio while it speaks, reasons and calls tools. The card reports 76.6 on Omni-StreamingEval, 86.4 on FDB v1.5 and 60.0 on FDB v3, calling it SOTA among omni models under 100B. These are the developers' own measurements.

The on-device claim: Lookahead Expert Scheduling 2.0 cuts memory by 82% (42.4 to 7.58 GiB) and P95 frame-level decision latency from 2.28 s to 0.88 s, enabling real-time local full-duplex on an M4 iPad. That figure applies to the developers' scheduling stack. The plain GGUF files in the repository are much larger.

| GGUF file | Size (checked in repo) |
|---|---|
| mix_q3gud_im | about 15.5 GB |
| Q4_K_M | about 21.2 GB |
| Q8_0 | about 36.9 GB |

Sources: [MiniCPM-o-5_5-gguf file list](https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf)

The server command, as on the card:

```bash
# after installing minicpmo-utils[all]
minicpmo-serve --model-path openbmb/MiniCPM-o-5_5 --host 0.0.0.0 --port 8000 --device cuda --dtype bfloat16 --api-key secret
```

Defaults are one active session and 900 seconds per session. For local use the card points to `llama.cpp-omni` with the GGUF weights. Korean is not in the card's language list (English and Chinese only).

## Dory2.0-4B: the same weights, one to four times

- Model card: [nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF), report: [arXiv 2612.47240](https://arxiv.org/abs/2612.47240)
- OpenMDW-1.1 license, 4B, up to 256K context, released 2026-12-22, English

A looped model: a shared 24-layer block is repeated 1 to 4 times per request, adding compute without adding parameters. Per the card, going from one loop to four lifts AIME25 from 74.8 to 94.6 and SWE-bench Verified from 47.1 to 65.5. With last-loop KV caching, attention KV memory stays at the one-loop footprint whatever the loop count.

| Benchmark (card table) | Dory2.0 K=1 | K=4 | Qwen3.5 9B |
|---|---|---|---|
| GDPval (Elo) | 651 | 943 | 546 |
| Terminal-Bench 2.1 | 14.5 | 30.1 | 24.2 |
| GPQA | 65.7 | 75.6 | 80.9 |
| HLE | 8.5 | 15.8 | 15.4 |

Sources: [Dory2.0-4B GGUF model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF)

> **Not yet disclosed:** quantized GGUFs (the repository holds one BF16 file) and measured speed or memory on edge devices. llama.cpp support is not in a release yet, so you build the PR branch the card points to.

On GPQA even four loops stay below Qwen3.5 9B (80.9). Treat it less as a model that wins every row and more as one where the loop count trades accuracy against cost. The card's server command (Linux CUDA, two loops):

```bash
# after building the nemotron-academia branch (revision c7a2009)
./build-cuda/bin/llama-server -m ./NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16.gguf --alias dory \
    --host 127.0.0.1 --port 8080 -ngl 999 --ctx-size 4096 --parallel 1 --flash-attn on \
    --jinja --reasoning on \
    --override-kv "dory2.num_loops=int:2,dory2.recurrent_kv_cache_mode=str:per_loop"
```

## What fits on a device

Only TinyASR is app-sized: about 100 MiB of memory and Apache 2.0, with the open question being on-board speed. MiniCPM-o 5.5's 7.58 GiB comes from the optimized engine, so plan for 15–37 GB with plain GGUF. Dory2.0-4B ships only in BF16, so 8 GB-class devices should wait for a quantized build.
