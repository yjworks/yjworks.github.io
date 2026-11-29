---
title: "바나나파이 M2C, 239달러에 5G를 얹었고 BSP는 아직입니다"
seoTitle: "바나나파이 BPI-M2C 스펙·가격: 유니SoC UIS7885 8코어·5G·NPU 8TOPS·239달러"
date: 2026-11-30T04:42:22+09:00
slug: "embedded-banana-pi-bpi-m2c"
summary: "바나나파이가 유니SoC UIS7885에 4GB 메모리, 128GB eMMC, 5G 모뎀, 8TOPS NPU를 올린 BPI-M2C를 239달러에 주문받기 시작했습니다. 라즈베리파이 5 가격 인상과 나란히 놓고, 현장 장비에 올릴 때 확인할 전원과 소프트웨어 지원을 정리했습니다."
tags: ["SBC", "Global"]
categories: ["Deep Dive"]
cover:
  image: "/images/posts/embedded-banana-pi-bpi-m2c.ko.png"
  alt: "커버 카드: 바나나파이 BPI-M2C 239달러, 8코어, 메모리 4GB, NPU 8TOPS"
  relative: false
draft: false
reviewed: "2026-11-30"
reviewNote: "수치 확인 후 발행"
---

SIM 슬롯이 달린 보드가 필요해서 라즈베리파이 5와 모뎀 모듈을 따로 사 붙여 본 사람이라면, 처음부터 5G가 얹힌 85×56mm 보드가 반가울 겁니다.

바나나파이가 11월 말 BPI-M2C를 직접 주문받기 시작했습니다. 유니SoC UIS7885를 쓰고 가격은 239달러입니다.

| 항목 | BPI-M2C |
|---|---|
| SoC | Unisoc UIS7885, Cortex-A76 4개(1개는 2.7GHz)와 A55 4개 |
| 메모리·저장 | LPDDR4X 4GB, eMMC 128GB, microSD |
| NPU | 8 TOPS |
| 무선 | 5G·4G·3G·2G(나노 SIM), GNSS, Wi-Fi 5, 블루투스 5.0 |
| 유선·입출력 | 기가비트 이더넷(PoE는 외부 모듈), USB 2.0 4개, HDMI 1080p, MIPI-DSI·CSI, 40핀 GPIO |
| 크기 | 85 × 56mm |
| 가격 | 239달러 |

출처: [Notebookcheck(11월 28일)](https://www.notebookcheck.net/New-Raspberry-Pi-alternative-launches-with-eMMC-storage-an-NPU-and-Wi-Fi.1462317.0.html), [FOSSWire](https://fosswire.org/news/banana-pi-launches-bpi-m2c-sbc-with-unisoc-8-core-soc-and-in)

> **아직 공개되지 않은 것:** 전원 입력 전압과 소비전력, 국내 판매처와 국내 가격. 공식 데이터시트가 나오면 이 글을 고칩니다.

## 같은 돈이면 메모리가 아니라 무선과 NPU를 사는 보드입니다

라즈베리파이는 메모리값 상승으로 가격이 올랐습니다. 16GB Pi 5는 11월 2일 305달러에서 385달러가 됐고, 8GB는 보도에 따라 175~180달러입니다. 반면 M2C는 메모리가 4GB뿐이라 Notebookcheck도 로컬 LLM보다 영상 인식 쪽이 맞다고 짚었습니다. 239달러는 5G 모뎀, eMMC, 8TOPS NPU가 한 보드에 들어간 값으로 읽어야 합니다.

출처: [TechBriefly](https://techbriefly.com/2026/11/09/raspberry-pi-5-16gb-price-rises-to-385-amid-memory-shortages/), [OMG! Ubuntu](https://www.omgubuntu.co.uk/2026/11/raspberry-pi-5-price-goes-up-and-up)

## 현장 장비에 올리기 전에 볼 것 두 가지

첫째는 전원입니다. 두 기사 모두 입력 전압을 적지 않았으므로 데이터시트 없이 배터리나 24V 설비에 연결하면 안 됩니다. 둘째는 소프트웨어입니다. FOSSWire에 따르면 약속한 OS 이미지가 아직 다 나오지 않았고, 커스텀 리눅스를 빌드할 보드 지원 패키지도 완성되지 않았습니다. 양산 계획이 있다면 이 둘이 풀릴 때까지 기다리는 쪽이 안전하고, 5G 모뎀과 NPU 동작을 시험해 보려는 용도라면 지금 주문해도 됩니다.
