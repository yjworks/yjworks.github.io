---
title: "This Week's Small Models All Read Images"
seoTitle: "Unlimited-SVG, granite-docling-v2-2b and Mistral-Multimodal-Embed-1B: How to Run Them | Hugging Face Trending"
date: 2026-12-04T04:40:59+09:00
slug: "dev-unlimited-svg-granite-docling-mistral-embed"
summary: "From Hugging Face trending: Baidu's Unlimited-SVG turns images into SVG, IBM's granite-docling-v2-2b turns document pages into structured markup, and Mistral-Multimodal-Embed-1B puts images, video and text in one space. Licenses, sizes, run code and what to check before edge deployment."
tags: ["Hugging Face"]
categories: ["Dev Picks"]
cover:
  image: "/images/posts/dev-unlimited-svg-granite-docling-mistral-embed.en.png"
  alt: "Cover card: Unlimited-SVG 3B (about 0.5B active), granite-docling-v2-2b 95.8% document conversion, Mistral-Multimodal-Embed-1B 1.24B with 80.2 image retrieval"
  relative: false
draft: false
reviewed: "2026-12-04"
---

Turn a scan into structure, a drawing into editable vectors, and a photo library into something you can search with words: how many models does that take? On the [Hugging Face trending page](https://huggingface.co/models?sort=trending) on December 4, 2026 (KST), three models in the 1–3B range all take images as input. Sizes, licenses and code below come from each model card.

## Unlimited-SVG: image to editable SVG

- Model card: [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- MIT license, 3B (BF16), mixture-of-experts with about 0.5B active per token
- Release notes dated 2026/12/01

Built on DeepSeek-OCR. The card says its DeepEncoder compresses a 2048×2048 image into 1,024 vision tokens, which is what makes long SVG output practical for a compact model. The card lists no benchmark results, so conversion quality is something to test yourself.

```python
from transformers import AutoModel
model = AutoModel.from_pretrained("baidu/Unlimited-SVG", trust_remote_code=True, device_map="auto")
```

It needs `trust_remote_code=True`, so read the repo's code before the first run. The card also has a full script (`infer_hf.py`) that pads the image to 2048×2048 and calls `model.infer(...)`.

## granite-docling-v2-2b: document pages to DocLang

- Model card: [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- Apache 2.0, 2.2B core model (the Hub lists 3B)

It converts a page image into an XML-style markup (DocLang) recording each element's type, position, reading order and content: text, tables, LaTeX formulas, code, picture captions, headers and footers. `docling-core` exports it to Markdown, HTML or JSON.

| Metric | Value (developer-reported) |
|---|---|
| Content 1−NED, pooled over 20,502 pages from 10 benchmarks | 95.8% |
| OmniDocBench 1.6 | 95.6 |
| DocLayNet v1 | 98.2 |
| olmOCR-Bench | 98.2 |

Sources: [granite-docling-v2-2b model card](https://huggingface.co/ibm-granite/granite-docling-v2-2b)

> **Not yet disclosed:** the exact release date (the card gives none), and measured speed on laptops or edge devices. Throughput is only given for one H100: about 10.1 pages/s.

The authors used their own hand-revised ground truth, so the scores aren't directly comparable with public leaderboards. The code is the card's quick start:

```python
import torch
from PIL import Image
from transformers import AutoModelForImageTextToText, AutoProcessor

model_id = "ibm-granite/granite-docling-v2-2b"
processor = AutoProcessor.from_pretrained(model_id)
model = AutoModelForImageTextToText.from_pretrained(model_id, dtype=torch.bfloat16, device_map="cuda")

image = Image.open("page.png").convert("RGB")
messages = [{"role": "user", "content": [
    {"type": "image", "image": image},
    {"type": "text", "text": "<doclang>"},
]}]
inputs = processor.apply_chat_template(
    messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt",
).to(model.device, dtype=torch.bfloat16)

output = model.generate(**inputs, max_new_tokens=16384, do_sample=False)
doclang = processor.decode(output[0, inputs["input_ids"].shape[1]:], skip_special_tokens=False)
doclang = doclang.removesuffix(processor.tokenizer.eos_token)
print(doclang)
```

Keep special tokens when decoding. The card warns that stripping them removes the DocLang tags and location tokens.

## Mistral-Multimodal-Embed-1B: images, video and text in one space

- Model card: [mistralai/Mistral-Multimodal-Embed-1B](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B)
- Apache 2.0, 1.24B (vision 409M, spatio-temporal encoder 50M, text 783M)

A dual encoder mapping images, video and multilingual text into a shared 1,024-dimensional space, for text-to-image/video search, visual search, zero-shot classification and deduplication. The card compares it with 13 open encoders up to 4B parameters and says it is the best image and video retriever among them.

| Metric (zero-shot, per the card) | Score |
|---|---|
| Image retrieval | 80.2 |
| Image classification | 79.2 |
| Video retrieval | 64.0 |
| Video classification | 57.0 |

Sources: [Mistral-Multimodal-Embed-1B model card](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B)

On video classification, Qwen3-VL-Embedding-2B (57.8) is ahead. Start with Sentence Transformers:

```python
# pip install sentence-transformers[image,video] opencv-python-headless torchcodec
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("mistralai/mistral-multimodal-embed-1B", trust_remote_code=True)
text_embeddings = model.encode(texts)
image_embeddings = model.encode(images)
image_text_similarity = model.similarity(image_embeddings, text_embeddings)
```

## Putting them on a device

None of the three cards report measured speed on a Raspberry Pi 5 or Jetson. By size alone, the 1.24B embedder is the lightest, and the document converter's example assumes `device_map="cuda"`. On licensing, Unlimited-SVG is MIT and the other two are Apache 2.0.
