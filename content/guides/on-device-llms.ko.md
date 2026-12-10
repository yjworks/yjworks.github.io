---
title: "온디바이스 모델, 파라미터보다 먼저 볼 것은 라이선스와 입력"
seoTitle: "온디바이스 AI 모델 비교 2026: MiniCPM5-2B·LFM3-Omni-2B·Unlimited-OCR-2·granite-docling 크기·라이선스"
date: 2026-12-11T03:24:35+09:00
lastmod: 2026-12-11T03:24:35+09:00
slug: "on-device-llms"
summary: "MiniCPM5-2B, LFM3-Omni-2B, Unlimited-OCR-2, Unlimited-SVG, granite-docling-v2-2b, Mistral-Multimodal-Embed-1B를 크기·라이선스·입력·기기 실행 정보 기준으로 한 표에 모았습니다. 새 모델이 트렌딩에 오르면 갱신합니다."
tags: ["Hugging Face"]
hubTags: ["Hugging Face"]
cover:
  image: "/images/posts/guide-on-device-llms.ko.png"
  alt: "비교 가이드 카드: 온디바이스 모델 6종, 최소 1.24B(Mistral-Multimodal-Embed-1B), 최대 3.34B(Unlimited-OCR-2), 최대 컨텍스트 131,072토큰(MiniCPM5-2B)"
  relative: false
draft: false
reviewed: "2026-12-11"
---
작은 모델은 "몇 B냐"보다 "무엇을 넣고 무엇을 받느냐", 그리고 "제품에 넣어도 되는 라이선스냐"에서 먼저 갈립니다. 이 페이지는 DigitalBrain이 Hugging Face 트렌딩에서 다룬 4B 이하 모델을 한 표에 모으고, 새 모델이 나오면 표와 판단 기준을 갱신합니다. 수치는 각 심층 글의 출처(모델 카드)에서 확인된 것이고, 확인되지 않은 칸은 "확인 필요"로 둡니다.

## 한눈에 비교

| 모델 | 제작 | 크기 | 라이선스 | 입력 → 출력 | 기기 실행 정보 |
|---|---|---|---|---|---|
| MiniCPM5-2B | OpenBMB | 2.52B (dense), 컨텍스트 131,072 | Apache-2.0 | 텍스트 → 텍스트 | GGUF·MLX·GPTQ·LiteRT 제공 |
| LFM3-Omni-2B | Liquid AI | 2.17B, 컨텍스트 32K | LFM Open License v1.0 (연 매출 1,000만 달러 이상 법인의 상업 이용 불가) | 텍스트·이미지·영상·16kHz 오디오 → 텍스트·24kHz 음성 | GGUF Q4_K_M 1.1GB + 프로젝터 0.29GB |
| Unlimited-OCR-2 | Baidu | 3.34B, BF16 약 6.7GB | MIT | 여러 쪽 문서 이미지 → 텍스트 | 공식 예제는 CUDA GPU 기준 |
| Unlimited-SVG | Baidu | 3B (MoE, 토큰당 활성 약 0.5B) | MIT | 이미지 → SVG | 확인 필요 |
| granite-docling-v2-2b | IBM | 2.2B | Apache-2.0 | 문서 페이지 이미지 → DocLang | H100 한 장 기준 초당 약 10.1쪽 |
| Mistral-Multimodal-Embed-1B | Mistral AI | 1.24B | Apache-2.0 | 이미지·영상·텍스트 → 1,024차원 임베딩 | 확인 필요 |

출처: [MiniCPM5-2B 모델 카드](https://huggingface.co/openbmb/MiniCPM5-2B), [LFM3-Omni-2B 모델 카드](https://huggingface.co/LiquidAI/LFM3-Omni-2B), [LFM3-Omni-2B GGUF 파일 목록](https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF), [Unlimited-OCR-2 모델 카드](https://huggingface.co/baidu/Unlimited-OCR-2), [Unlimited-SVG 모델 카드](https://huggingface.co/baidu/Unlimited-SVG), [granite-docling-v2-2b 모델 카드](https://huggingface.co/ibm-granite/granite-docling-v2-2b), [Mistral-Multimodal-Embed-1B 모델 카드](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B)

크기는 모델 카드 표기 기준이고, 같은 모델도 허브 표기와 카드 설명이 다를 수 있습니다(granite-docling은 허브 표기 3B). 컨텍스트 길이는 카드에서 확인한 모델만 적었습니다. 벤치마크는 모두 제작사가 직접 잰 값이라 모델끼리 점수를 바로 비교하지 않았고, Raspberry Pi 5·Jetson에서 잰 속도는 어느 모델도 카드에 없습니다. 9B 모델(Apple LensVLM-9B, 샤오미 MiMo-V2.6-Distill-Qwen-9B)과 125B급 Qwen3.8-Flash-Next는 이 표의 4B 이하 기준에서 뺐습니다.

## 쓰려는 일부터 정합니다

- **서버 없이 로컬에서 코딩·에이전트를 돌린다** → 표에서 텍스트 전용에 컨텍스트가 가장 긴(131,072) MiniCPM5-2B입니다. Apache-2.0이고 GGUF·MLX·GPTQ·LiteRT가 공개 당일부터 함께 나왔습니다.
- **음성·카메라가 달린 기기에서 모델 개수를 줄인다** → LFM3-Omni-2B가 오디오·이미지·영상을 한 모델로 받습니다. 대신 연 매출 1,000만 달러 이상 법인은 상업 이용이 안 되니 회사 규모부터 확인해야 합니다.
- **긴 PDF·매뉴얼을 텍스트로 옮긴다** → 여러 쪽을 한 요청으로 읽는 Unlimited-OCR-2(MIT)나 표·수식·코드까지 구조로 내보내는 granite-docling-v2-2b(Apache-2.0)입니다. 두 모델 모두 카드 예제가 GPU 기준입니다.
- **그림을 편집 가능한 벡터로 바꾼다** → Unlimited-SVG(MIT)입니다. 모델 카드에 벤치마크 수치가 없어 변환 품질은 직접 돌려 봐야 합니다.
- **이미지·영상 검색이나 중복 제거** → 표에서 가장 작은 1.24B의 Mistral-Multimodal-Embed-1B(Apache-2.0)입니다.
- **제품에 넣을 라이선스가 조건 없이 필요하다** → 표에서 LFM3-Omni-2B만 매출 조건이 붙고, 나머지 다섯은 MIT 또는 Apache-2.0입니다.

## 심층 글

- [이번 주 소형 모델은 전부 이미지를 읽습니다](/2026/12/04/dev-unlimited-svg-granite-docling-mistral-embed/) — Unlimited-SVG, granite-docling-v2-2b, Mistral-Multimodal-Embed-1B
- [기기에 바로 올릴 쪽은 LFM3-Omni-2B입니다](/2026/11/06/dev-lfm3-omni-unlimited-ocr-2/) — LFM3-Omni-2B와 Unlimited-OCR-2
- [9B 두 개, 하나는 압축해 읽고 하나는 증류해 배운다](/2026/10/01/dev-lensvlm-mimo-distill-9b/) — 이 표 밖의 9B 모델 두 개
- [미니CPM5는 이기고, 플래시넥스트는 아낀다](/2026/09/17/dev-minicpm5-qwen-flash-next/) — MiniCPM5-2B

## 업데이트 기록

- 2026-12-11: 첫 작성. 4B 이하 모델 6종.
