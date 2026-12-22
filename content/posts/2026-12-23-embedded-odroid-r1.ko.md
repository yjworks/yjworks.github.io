---
title: "오드로이드 R1, A78 4개에 7.5~15.5V 입력이지만 NPU는 잠겨 있다"
seoTitle: "오드로이드 R1 스펙·가격: Realtek RTD1501 Cortex-A78·2.5GbE·NVMe·$92부터"
date: 2026-12-23T03:06:52+09:00
slug: "embedded-odroid-r1"
summary: "하드커널이 Realtek RTD1501(Cortex-A78 4코어)에 2.5GbE와 NVMe 슬롯을 붙인 오드로이드 R1을 내놓았습니다. 7.5~15.5V 입력, 10.3W 부하 소비전력, 2GB·4GB 가격과 보도별 가격 차이, 블록 다이어그램에만 보이는 NPU를 정리했습니다."
tags: ["SBC", "Global"]
categories: ["Deep Dive"]
cover:
  image: "/images/posts/embedded-odroid-r1.ko.png"
  alt: "커버 카드: 오드로이드 R1 Cortex-A78 4코어 2.0GHz, 입력 7.5~15.5V, 부하 10.3W, 2GB 92달러"
  relative: false
draft: true
---

SBC에 NVMe와 2.5GbE를 붙이면 보통 RK3588 보드나 라즈베리파이 5를 떠올립니다. 하드커널의 오드로이드 R1은 그 자리에 Realtek RTD1501이라는 낯선 SoC를 올렸습니다.

하드커널이 12월 17일경 R1을 자사 온라인 스토어에 올렸습니다. Cortex-A78 4코어(기본 2.0GHz, 사용자 설정으로 최대 2.3GHz), Mali-G310 GPU, 2GB 또는 4GB LPDDR5를 쓰는 보드입니다.

| 항목 | 오드로이드 R1 |
|---|---|
| SoC | Realtek RTD1501, Cortex-A78 4코어 |
| GPU·영상 | Mali-G310 V5, 4K AV1·H.265·H.264·VP9 디코드, 4K H.265·H.264 인코드 |
| 메모리 | 2GB 또는 4GB LPDDR5(32비트) |
| 저장 | M.2 M-key(PCIe 3.0 x1), eMMC 모듈 소켓(16~256GB), 8MB SPI 플래시, microSD 없음 |
| 네트워크·USB | 2.5GbE, USB 3.0 2개, USB 2.0 2개, 무선 없음 |
| 확장 | 40핀·14핀 GPIO(3.3V, I2C·SPI·I2S·UART·PWM·ADC) |
| 전원 | DC 7.5~15.5V 배럴잭(12V/2A 권장), 유휴 약 3.1W, CPU 부하 약 10.3W |
| 크기 | 90 × 71 × 26mm(쿨러 포함), 75g |
| OS | 우분투 26.04.1, 안드로이드 16(리눅스 6.6 기반) |

출처: [CNX Software(12월 17일)](https://www.cnx-software.com/2026/12/17/odroid-r1-sbc-features-realtek-rtd1501-quad-core-cortex-a78-4k-multimedia-soc-up-to-4gb-lpddr5/), [The Gadgeteer(12월 20일)](https://the-gadgeteer.com/2026/12/20/odroid-r1-single-board-computer/)

> **아직 공개되지 않은 것:** NPU 지원 여부, 라즈베리파이 5·RK3588 보드와의 직접 비교 수치, 국내 판매처와 국내 가격. 공식 자료가 나오면 이 글을 고칩니다.

## 전원은 5V USB-C가 아니라 7.5~15.5V 배럴잭입니다

배터리나 로봇 전원에 바로 물리려는 팀에게는 이 입력 범위가 소식입니다. 12V 계열 전원에서 변환 회로 없이 받을 수 있는 폭이고, 5V만 받는 보드처럼 강압 회로를 따로 둘 필요가 줄어듭니다. 부하 소비전력은 우분투 데스크톱에서 stress-ng를 돌린 값으로 약 10.3W입니다. 하드커널은 2.3GHz 오버클럭에서도 스로틀링이 없었다고 밝혔지만 이는 제조사 시험이고, 엔클로저 안의 발열은 확인되지 않았습니다.

## NPU 3TOPS는 블록 다이어그램에만 있습니다

CNX Software에 따르면 RTD1501의 블록 다이어그램에는 3TOPS NPU와 HiFi4 DSP가 그려져 있지만 하드커널은 둘 다 언급하지 않았고, 지금은 지원되지 않을 가능성이 있습니다. 엣지 AI 용도로 고르려면 CPU와 Mali-G310 GPU(OpenCL 2.0)로 돌린다고 가정하는 편이 안전합니다.

## 가격은 2GB 92달러, 4GB 125달러로 보도됐습니다

CNX Software는 하드커널 온라인 스토어 기준 2GB 92달러, 4GB 125달러라고 적었습니다. The Gadgeteer는 2GB를 85달러로 적어 차이가 있습니다. 목적지에 따라 달라질 수 있어 구매 전 하드커널 페이지에서 확인해야 합니다. eMMC와 어댑터는 별도입니다. **한국 판매 정보는 확인되지 않았고**, 하드커널 직접 주문이 현재로선 경로입니다.

## 이 보드가 맞는 사람

NVMe 부팅이 되는 12V 전원 시제품, 4K 영상 재생·인코딩, 무선이 필요 없는 유선 장비라면 후보입니다. 하드커널은 R1이 이전 모델인 오드로이드 N2+(옥타코어 A73/A55)와 C5(쿼드 A55)보다 CPU 성능과 메모리 대역폭이 높다고 밝혔지만 수치는 이미지로만 공개됐습니다. 라즈베리파이 5나 RK3588 보드보다 빠르다는 주장은 아직 측정 자료가 없습니다.
