---
title: "이번 주 소형 모델은 전부 이미지를 읽습니다"
seoTitle: "Unlimited-SVG·granite-docling-v2-2b·Mistral-Multimodal-Embed-1B 사용법 | Hugging Face 트렌딩"
date: 2026-12-04T04:40:59+09:00
slug: "dev-unlimited-svg-granite-docling-mistral-embed"
summary: "Hugging Face 트렌딩에서 이미지를 SVG로 바꾸는 baidu Unlimited-SVG, 문서 페이지를 구조화 마크업으로 바꾸는 IBM granite-docling-v2-2b, 이미지·영상·텍스트를 한 공간에 넣는 Mistral-Multimodal-Embed-1B를 골라 라이선스와 크기, 실행 코드, 기기에 올릴 때 확인할 점을 정리했습니다."
tags: ["Hugging Face"]
categories: ["Dev Picks"]
cover:
  image: "/images/posts/dev-unlimited-svg-granite-docling-mistral-embed.ko.png"
  alt: "커버 카드: Unlimited-SVG 3B(활성 약 0.5B), granite-docling-v2-2b 문서 변환 95.8%, Mistral-Multimodal-Embed-1B 1.24B·이미지 검색 80.2"
  relative: false
draft: false
reviewed: "2026-12-04"
---

문서를 스캔해 구조로 바꾸고, 그림을 편집 가능한 벡터로 바꾸고, 사진을 말로 검색하려면 모델이 몇 개나 필요할까요? 2026년 12월 4일(KST) 기준 [Hugging Face 트렌딩](https://huggingface.co/models?sort=trending) 목록에는 파라미터 1~3B급 모델이 세 개 올라와 있고, 셋 다 입력이 이미지입니다. 크기, 라이선스, 실행 코드는 각 모델 카드에서 확인한 값입니다.

## Unlimited-SVG: 이미지를 편집 가능한 SVG로

- 모델 카드: [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- 라이선스 MIT, 3B(BF16), 전문가 혼합 구조로 토큰당 활성 약 0.5B
- 릴리스 노트 날짜 2026/12/01

DeepSeek-OCR을 바탕으로 만든 모델입니다. 카드에 따르면 DeepEncoder가 2048×2048 이미지를 비전 토큰 1,024개로 줄여, 긴 SVG 생성을 작은 모델로 가능하게 했다고 합니다. 카드에는 벤치마크 수치가 없습니다. 그래서 변환 품질은 직접 돌려 봐야 알 수 있습니다.

```python
from transformers import AutoModel
model = AutoModel.from_pretrained("baidu/Unlimited-SVG", trust_remote_code=True, device_map="auto")
```

`trust_remote_code=True` 가 필요하니 처음 돌릴 때는 저장소의 코드를 먼저 읽어 보세요. 이미지를 2048×2048로 패딩해 `model.infer(...)` 를 부르는 전체 스크립트(`infer_hf.py`)는 카드에 있습니다.

## granite-docling-v2-2b: 문서 페이지를 DocLang으로

- 모델 카드: [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- 라이선스 Apache 2.0, 핵심 모델 2.2B(허브 표기 3B)

페이지 이미지를 요소의 종류·위치·읽기 순서·내용을 담은 XML 계열 마크업(DocLang)으로 바꿉니다. 텍스트, 표, LaTeX 수식, 코드, 그림 캡션, 머리글·바닥글을 다루고, `docling-core` 로 Markdown·HTML·JSON으로 내보냅니다.

| 항목 | 값 (개발사 측정) |
|---|---|
| 10개 벤치마크 2만 502쪽 통합 content 1−NED | 95.8% |
| OmniDocBench 1.6 | 95.6 |
| DocLayNet v1 | 98.2 |
| olmOCR-Bench | 98.2 |

출처: [granite-docling-v2-2b 모델 카드](https://huggingface.co/ibm-granite/granite-docling-v2-2b)

> **아직 공개되지 않은 것:** 정확한 공개일(카드에 명시 없음), 노트북·엣지 기기에서의 실측 속도. 처리량은 H100 한 장 기준 초당 약 10.1쪽만 나와 있습니다.

카드는 개발사가 직접 고친 정답 데이터로 쟀기 때문에 공개 리더보드와 바로 비교할 수 없다고 밝힙니다. 코드는 카드의 빠른 시작 그대로입니다.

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

디코딩할 때 특수 토큰을 남겨야 합니다. 지우면 DocLang 태그와 위치 토큰이 사라진다고 카드가 경고합니다.

## Mistral-Multimodal-Embed-1B: 이미지·영상·텍스트를 한 공간에

- 모델 카드: [mistralai/Mistral-Multimodal-Embed-1B](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B)
- 라이선스 Apache 2.0, 1.24B (비전 409M, 시공간 인코더 50M, 텍스트 783M)

이미지·영상·다국어 텍스트를 1,024차원 공통 공간으로 보내는 이중 인코더입니다. 텍스트로 이미지·영상 검색, 시각 검색, 제로샷 분류, 중복 제거에 씁니다. 카드는 4B 이하 공개 인코더 13개와 비교해 이미지·영상 검색 1위라고 합니다.

| 지표 (제로샷, 카드 기재) | 점수 |
|---|---|
| 이미지 검색 | 80.2 |
| 이미지 분류 | 79.2 |
| 영상 검색 | 64.0 |
| 영상 분류 | 57.0 |

출처: [Mistral-Multimodal-Embed-1B 모델 카드](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B)

영상 분류는 Qwen3-VL-Embedding-2B(57.8)가 앞섭니다. 코드는 Sentence Transformers로 시작합니다.

```python
# pip install sentence-transformers[image,video] opencv-python-headless torchcodec
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("mistralai/mistral-multimodal-embed-1B", trust_remote_code=True)
text_embeddings = model.encode(texts)
image_embeddings = model.encode(images)
image_text_similarity = model.similarity(image_embeddings, text_embeddings)
```

## 기기에 올린다면

세 모델 모두 Raspberry Pi 5나 Jetson에서의 실측 속도는 카드에 없습니다. 크기만 보면 1.24B 임베딩 모델이 가장 가볍고, 문서 변환은 카드의 예제가 `device_map="cuda"` 를 전제로 합니다. 셋 중 라이선스 부담이 없는 쪽은 MIT인 Unlimited-SVG와 Apache 2.0인 나머지 둘입니다.
