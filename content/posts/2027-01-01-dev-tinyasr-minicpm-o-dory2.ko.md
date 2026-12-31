---
title: "36MiB 한국어 음성인식, 7.6GiB 옴니 모델, 루프 4번 도는 4B"
seoTitle: "TinyASR·MiniCPM-o 5.5·Dory2.0-4B 사용법 | Hugging Face 트렌딩 온디바이스"
date: 2027-01-01T03:06:05+09:00
slug: "dev-tinyasr-minicpm-o-dory2"
summary: "Hugging Face 트렌딩에서 Telegram의 온디바이스 음성인식 TinyASR, 35B-A3B 풀듀플렉스 옴니 모델 MiniCPM-o 5.5, 같은 가중치를 1~4번 반복해 쓰는 NVIDIA Dory2.0-4B를 골라 라이선스와 크기, 실행 코드, 기기에 올릴 때 확인할 점을 정리했습니다."
tags: ["Hugging Face"]
categories: ["Dev Picks"]
cover:
  image: "/images/posts/dev-tinyasr-minicpm-o-dory2.ko.png"
  alt: "커버 카드: TinyASR 한국어 모델 36.0MiB, MiniCPM-o 5.5 온디바이스 메모리 7.58GiB, Dory2.0-4B 루프 4회 AIME25 94.6"
  relative: false
draft: true
---

한국어 음성인식 모델 하나가 36MiB라면, 앱에 넣어도 되는 크기일까요? 2027년 1월 1일(KST) 기준 [Hugging Face 트렌딩](https://huggingface.co/models?sort=trending) 상위권에는 용량을 줄인 쪽(TinyASR), 메모리를 줄인 쪽(MiniCPM-o 5.5), 같은 가중치를 반복해 계산을 늘린 쪽(Dory2.0-4B)이 함께 올라와 있습니다. 크기·라이선스·수치는 각 모델 카드에서 확인한 값입니다.

## TinyASR: 한국어 팩 36.0MiB

- 모델 카드: [TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR) (코드: [dkaraush/tinyasr](https://github.com/dkaraush/tinyasr))
- 라이선스 Apache 2.0, 2026-12-17 공개, INT4 양자화 Zipformer, 75개 언어

언어 묶음별로 약 30~38MiB(gzip) 모델을 받아 쓰고, 실행 메모리는 약 100MiB라고 카드가 밝힙니다. 스트리밍 인식과 전체 문맥 2차 패스, 문장부호, 단어 타임스탬프, Silero VAD, 78개 언어 음성 언어 식별(`tinylid`)이 함께 들어 있습니다. Rust 라이브러리이고 C API와 WebAssembly 빌드를 쓸 수 있습니다.

| 항목 | 값 (카드 기재) |
|---|---|
| 한국어 팩 크기 | 36.0MiB |
| FLEURS 한국어 | 5.5 (MLKit 8.2, Apple Speech 5.3, Apple Dict 8.5) |
| Common Voice 17 한국어 | 5.1 (MLKit 11.9, Apple Speech 6.4, Apple Dict 15.9) |
| 속도 (전체 문맥 2차 패스, beam=4) | Galaxy Z Fold7 약 39배속, Apple M5 Pro 4스레드 약 120배속 |

출처: [TinyASR 모델 카드](https://huggingface.co/TelegramMessenger/TinyASR)

> **아직 공개되지 않은 것:** 라즈베리파이 5·Jetson 같은 보드의 실측 속도. 카드의 속도는 스마트폰과 맥 기준입니다. 한국어 칸은 값이 하나만 적혀 있어 표 머리글의 WER/CER 중 어느 쪽인지 카드만으로는 단정하기 어렵습니다.

한국어에서는 Apple Speech(FLEURS 5.3)가 근소하게 앞서고, Common Voice에서는 TinyASR가 Apple Speech(6.4)보다 낮은 5.1입니다. 한쪽이 일방적으로 이기는 구도는 아닙니다. 카드의 빌드 방법은 아래와 같습니다.

```bash
git clone https://github.com/dkaraush/tinyasr.git
cd tinyasr
cargo build --release --features c-api
# 라이브러리: target/release/libtinyasr.a, 헤더: include/tinyasr.h, include/tinylid.h

# 모델 한 개만 받을 때 (카드의 예시는 en-ru-uk 팩)
hf download TelegramMessenger/TinyASR models/en-ru-uk.tzf.gz --local-dir .
```

한국어 팩의 정확한 파일 이름은 카드 예시에 없으니 저장소의 `models/` 목록에서 확인하세요.

## MiniCPM-o 5.5: 35B-A3B인데 메모리는 7.58GiB

- 모델 카드: [openbmb/MiniCPM-o-5_5](https://huggingface.co/openbmb/MiniCPM-o-5_5), GGUF: [openbmb/MiniCPM-o-5_5-gguf](https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf)
- 라이선스 Apache 2.0, 35B-A3B MoE, 2026-12-28 공개, 영어·중국어

영상과 음성을 계속 받으면서 말하고, 생각하고, 도구까지 부르는 풀듀플렉스 옴니 에이전트 모델입니다. 카드는 Omni-StreamingEval 76.6, FDB v1.5 86.4, FDB v3 60.0을 "100B 미만 옴니 모델 중 최고"라고 적습니다. 모두 개발사 측정값입니다.

온디바이스 쪽 수치는 이렇습니다. Lookahead Expert Scheduling 2.0으로 메모리가 42.4GiB에서 7.58GiB로 82% 줄고, 프레임 단위 판단 지연(P95)이 2.28초에서 0.88초가 되어 M4 iPad에서 실시간 로컬 풀듀플렉스가 가능하다고 합니다. 이 수치는 개발사의 스케줄링 최적화를 쓴 경우입니다. 저장소의 일반 GGUF 파일은 크기가 훨씬 큽니다.

| GGUF 파일 | 크기 (저장소 확인) |
|---|---|
| mix_q3gud_im | 약 15.5GB |
| Q4_K_M | 약 21.2GB |
| Q8_0 | 약 36.9GB |

출처: [MiniCPM-o-5_5-gguf 파일 목록](https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf)

서버로 돌리는 명령은 카드 그대로입니다.

```bash
# minicpmo-utils[all] 설치 후
minicpmo-serve --model-path openbmb/MiniCPM-o-5_5 --host 0.0.0.0 --port 8000 --device cuda --dtype bfloat16 --api-key secret
```

기본 설정은 동시 세션 1개, 세션당 900초입니다. 기기 내 실행은 카드가 `llama.cpp-omni` 와 GGUF 가중치를 안내합니다. 한국어 지원은 카드 언어 목록에 없습니다(영어·중국어).

## Dory2.0-4B: 같은 가중치를 1~4번 돌린다

- 모델 카드: [nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF), 기술 보고서: [arXiv 2612.47240](https://arxiv.org/abs/2612.47240)
- 라이선스 OpenMDW-1.1, 4B, 컨텍스트 최대 256K, 2026-12-22 공개, 영어

공유 블록(24개 층)을 요청마다 1~4번 반복해 파라미터를 늘리지 않고 계산량을 키우는 루프형 모델입니다. 카드에 따르면 1루프에서 4루프로 가면 AIME25가 74.8에서 94.6으로, SWE-bench Verified가 47.1에서 65.5로 오릅니다. 마지막 루프의 KV 캐시만 두면 어텐션 KV 메모리는 루프 수와 관계없이 1루프 수준에 머뭅니다.

| 벤치마크 (카드 표) | Dory2.0 K=1 | K=4 | Qwen3.5 9B |
|---|---|---|---|
| GDPval (Elo) | 651 | 943 | 546 |
| Terminal-Bench 2.1 | 14.5 | 30.1 | 24.2 |
| GPQA | 65.7 | 75.6 | 80.9 |
| HLE | 8.5 | 15.8 | 15.4 |

출처: [Dory2.0-4B GGUF 모델 카드](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF)

> **아직 공개되지 않은 것:** 양자화 GGUF(저장소에는 BF16 파일 하나뿐), 엣지 기기 속도·메모리 실측. llama.cpp 지원은 아직 릴리스에 들어가지 않아 카드가 안내하는 PR 브랜치를 직접 빌드해야 합니다.

GPQA에서는 4루프도 Qwen3.5 9B(80.9)에 못 미칩니다. 모든 표에서 이기는 모델이 아니라, 루프 수로 정확도와 비용을 고르는 모델로 보는 편이 맞습니다. 카드의 서버 실행 명령(Linux CUDA, 2루프)은 아래와 같습니다.

```bash
# nemotron-academia 브랜치(리비전 c7a2009)를 빌드한 뒤
./build-cuda/bin/llama-server -m ./NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16.gguf --alias dory \
    --host 127.0.0.1 --port 8080 -ngl 999 --ctx-size 4096 --parallel 1 --flash-attn on \
    --jinja --reasoning on \
    --override-kv "dory2.num_loops=int:2,dory2.recurrent_kv_cache_mode=str:per_loop"
```

## 기기에 올린다면

세 모델의 성격이 다릅니다. 앱에 바로 넣을 수 있는 크기는 TinyASR뿐이고, 100MiB 안팎 메모리와 Apache 2.0이라 부담이 적습니다. 보드 위 실측이 없다는 점만 확인하면 됩니다. MiniCPM-o 5.5는 7.58GiB 수치가 최적화 엔진 기준이라 일반 GGUF는 15~37GB급으로 봐야 하고, Dory2.0-4B는 BF16만 있어 8GB급 기기에서는 양자화본이 나오기 전까지 기다려야 합니다. 모르는 부분은 위 상자에 적어 두었습니다.
