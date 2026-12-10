---
title: "On-Device Models: Check the License and the Input Before the Parameter Count"
seoTitle: "On-Device AI Models Compared 2026: MiniCPM5-2B, LFM3-Omni-2B, Unlimited-OCR-2, granite-docling Size and License"
date: 2026-12-11T03:24:35+09:00
lastmod: 2026-12-11T03:24:35+09:00
slug: "on-device-llms"
summary: "MiniCPM5-2B, LFM3-Omni-2B, Unlimited-OCR-2, Unlimited-SVG, granite-docling-v2-2b and Mistral-Multimodal-Embed-1B in one table: size, license, input and what's known about running them on a device. Updated when a new model trends."
tags: ["Hugging Face"]
hubTags: ["Hugging Face"]
cover:
  image: "/images/posts/guide-on-device-llms.en.png"
  alt: "Guide card: six on-device models, smallest 1.24B (Mistral-Multimodal-Embed-1B), largest 3.34B (Unlimited-OCR-2), longest context 131,072 tokens (MiniCPM5-2B)"
  relative: false
draft: false
reviewed: "2026-12-11"
---
With small models, "how many B" matters less than what goes in, what comes out, and whether the license lets you ship it. This page collects the models of 4B parameters or less that DigitalBrain has covered from Hugging Face trending into one table, and is updated when a new one shows up. Every number comes from the model cards cited in the linked deep dives; anything we couldn't confirm is marked TBC.

## At a glance

| Model | Maker | Size | License | Input → output | On-device info |
|---|---|---|---|---|---|
| MiniCPM5-2B | OpenBMB | 2.52B (dense), 131,072 context | Apache-2.0 | text → text | GGUF, MLX, GPTQ, LiteRT released |
| LFM3-Omni-2B | Liquid AI | 2.17B, 32K context | LFM Open License v1.0 (no commercial use for entities with $10M+ annual revenue) | text, image, video, 16kHz audio → text, 24kHz speech | GGUF Q4_K_M 1.1GB + 0.29GB projector |
| Unlimited-OCR-2 | Baidu | 3.34B, about 6.7GB in BF16 | MIT | multi-page document images → text | Official example targets a CUDA GPU |
| Unlimited-SVG | Baidu | 3B (MoE, about 0.5B active per token) | MIT | image → SVG | TBC |
| granite-docling-v2-2b | IBM | 2.2B | Apache-2.0 | document page image → DocLang | About 10.1 pages/s on one H100 |
| Mistral-Multimodal-Embed-1B | Mistral AI | 1.24B | Apache-2.0 | image, video, text → 1,024-dim embedding | TBC |

Sources: [MiniCPM5-2B model card](https://huggingface.co/openbmb/MiniCPM5-2B), [LFM3-Omni-2B model card](https://huggingface.co/LiquidAI/LFM3-Omni-2B), [LFM3-Omni-2B GGUF files](https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF), [Unlimited-OCR-2 model card](https://huggingface.co/baidu/Unlimited-OCR-2), [Unlimited-SVG model card](https://huggingface.co/baidu/Unlimited-SVG), [granite-docling-v2-2b model card](https://huggingface.co/ibm-granite/granite-docling-v2-2b), [Mistral-Multimodal-Embed-1B model card](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B)

Sizes follow each model card; the hub's label can differ (the hub lists granite-docling as 3B). Context length is given only where the card states it. All benchmark scores are measured by the makers, so we don't line scores up across models, and none of the cards report speed on a Raspberry Pi 5 or Jetson. The 9B models (Apple LensVLM-9B, Xiaomi MiMo-V2.6-Distill-Qwen-9B) and the 125B-class Qwen3.8-Flash-Next sit outside this table's 4B-and-under cutoff.

## Start from the job

- **Run coding or agent work locally, no server**: MiniCPM5-2B, the text-only model with the longest context in the table (131,072). Apache-2.0, with GGUF, MLX, GPTQ and LiteRT released on day one.
- **Cut the number of models on a device with a mic and camera**: LFM3-Omni-2B takes audio, images and video in one model. Entities with $10M+ annual revenue can't use it commercially, so check your company's size first.
- **Turn long PDFs or manuals into text**: Unlimited-OCR-2 (MIT) reads many pages in one request; granite-docling-v2-2b (Apache-2.0) exports tables, formulas and code as structure. Both cards' examples assume a GPU.
- **Turn a picture into editable vectors**: Unlimited-SVG (MIT). Its card has no benchmark numbers, so you'll have to judge conversion quality yourself.
- **Image or video search, deduplication**: Mistral-Multimodal-Embed-1B (Apache-2.0), the smallest here at 1.24B.
- **You need a license with no conditions**: only LFM3-Omni-2B carries a revenue condition; the other five are MIT or Apache-2.0.

## Deep dives

- [This Week's Small Models All Read Images](/en/2026/12/04/dev-unlimited-svg-granite-docling-mistral-embed/): Unlimited-SVG, granite-docling-v2-2b, Mistral-Multimodal-Embed-1B
- [LFM3-Omni-2B Is the One You Can Put on a Device Today](/en/2026/11/06/dev-lfm3-omni-unlimited-ocr-2/): LFM3-Omni-2B and Unlimited-OCR-2
- [Two 9B Models: One Reads Compressed, One Learns Distilled](/en/2026/10/01/dev-lensvlm-mimo-distill-9b/): two 9B models outside this table
- [MiniCPM5 Wins Big, Flash-Next Spends Small](/en/2026/09/17/dev-minicpm5-qwen-flash-next/): MiniCPM5-2B

## Update log

- 2026-12-11: First version. Six models of 4B parameters or less.
