---
title: "리컴퓨터 J6015, 8,499달러에 128GB와 카메라 8대를 담았다"
seoTitle: "시드 reComputer J6015 vs J6014 스펙·가격: Jetson Thor T5000·128GB·19~48V·8,499달러"
date: 2026-12-30T03:06:35+09:00
slug: "embedded-seeed-recomputer-j6015"
summary: "시드 스튜디오가 Jetson Thor T5000 모듈을 넣은 로봇용 박스 reComputer J6015를 8,499달러에 내놓았습니다. T4000을 쓰는 J6014(5,999달러)와 메모리·연산·포트를 비교하고, 19~48V 입력과 공개되지 않은 소비전력을 로봇 설계 관점에서 정리했습니다."
tags: ["AI Device", "Robot", "Global"]
categories: ["Deep Dive"]
cover:
  image: "/images/posts/embedded-seeed-recomputer-j6015.ko.png"
  alt: "커버 카드: reComputer J6015 2,070 FP4 TFLOPS, 128GB 메모리, 입력 19~48V, 8,499달러"
  relative: false
draft: true
---

Jetson Thor를 로봇에 올리려면 모듈 말고도 전원부, CAN, 카메라 입력, 방열 구조를 직접 설계해야 합니다. 시드 스튜디오의 reComputer J6015는 그 작업을 완제품 한 상자로 대신하겠다는 제품입니다.

CNX Software가 12월 21일 소개한 J6015는 Jetson Thor T5000 모듈과 128GB LPDDR5X, 1TB 산업용 SSD를 넣고 8,499달러에 판매됩니다. 같은 J601 캐리어 보드에 T4000 모듈과 64GB를 얹은 J6014는 5,999달러입니다.

| 항목 | J6015 | J6014 |
|---|---|---|
| 모듈 | Jetson Thor T5000 | Jetson Thor T4000 |
| AI 연산 | 최대 2,070 FP4 TFLOPS(sparse) | 최대 1,200 FP4 TFLOPS |
| 메모리 | 128GB LPDDR5X(256비트, 273GB/s) | 64GB LPDDR5X |
| 저장 | 1TB 산업용 M.2 SSD | 1TB SSD |
| 가격 | 8,499달러 | 5,999달러 |
| 10GbE·CAN | 4포트·CAN-FD 4개 | 3포트·CAN 2개(Unite.AI 보도) |
| 전원 입력 | 19~48V DC, XT30 | 19~48V DC |
| 크기·무게 | 178 × 160 × 98mm, 312g | — |
| 동작 온도 | -10~60°C | — |
| 소프트웨어 | JetPack 7.2(Ubuntu 24.04) | — |

출처: [CNX Software(12월 21일)](https://www.cnx-software.com/2026/12/21/recomputer-j6015-a-compact-nvidia-jetson-thor-t5000-edge-ai-box-for-robotics-and-physical-ai/), [Unite.AI](https://unite.ai/seeed-studio-launches-recomputer-j6015-edge-ai-computer-for-robotics), [Seeed 블로그(12월 23일)](https://www.seeedstudio.com/blog/2026/12/23/recomputer-j6015-nvidia-jetson-thor-robotics-physical-ai/)

> **아직 공개되지 않은 것:** 소비전력과 전력 모드, J6014의 크기·무게·온도 사양, 국내 판매처와 국내 가격. 공식 자료가 나오면 이 글을 고칩니다.

## 2,070 TFLOPS는 모듈의 최대값입니다

Unite.AI는 2,070 TFLOPS가 T5000 모듈의 피크 수치이지 애플리케이션 벤치마크가 아니라고 짚었습니다. 두 모델의 공개 수치만 나누면 J6015는 J6014보다 연산이 약 1.7배, 메모리가 2배입니다. 가격은 약 1.4배(8,499 ÷ 5,999)입니다. 큰 모델이나 여러 센서 스트림을 메모리에 올려야 한다면 두 번째 열이 판단 기준이고, 작은 모델 한두 개만 돌린다면 J6014로도 충분한지 먼저 따져 볼 만합니다.

## 19~48V 입력과 24V 230W 어댑터가 따라옵니다

입력은 XT30 커넥터의 19~48V DC이고, 24V 230W 어댑터와 케이블이 기본 구성에 들어 있습니다. 24V나 48V 배터리 팩을 쓰는 이동형 로봇이라면 별도 강압 없이 받을 수 있는 폭입니다. 다만 소비전력과 전력 모드는 공개되지 않았습니다. 230W는 어댑터 용량이지 장비의 실제 사용량이 아니므로, 배터리 용량과 방열 설계는 실측 전까지 "확인 필요"입니다.

## 카메라 8대와 CAN-FD 4개가 박스에 있습니다

FAKRA 커넥터 2개로 GMSL2 카메라를 8대까지 받고(MAX96712 디시리얼라이저), CAN-FD 4개, RS-485와 RS-232/422/485, 10GbE 4포트, USB 3.2 Type-A 4개를 제공합니다. 휴머노이드나 AMR처럼 카메라와 모터 드라이브를 한 컴퓨터에 모으는 구조에 맞춘 구성입니다. 반면 팬 커넥터 2개가 있어 팬 방열 구조라는 점, 312g이라는 무게는 소형 로봇의 중량 예산에서 따로 계산해야 합니다.

## 한국에서는 시드 직접 구매가 현재로선 경로입니다

판매 정보는 시드 스튜디오 판매 페이지에 있고, 국내 판매처와 국내 가격은 확인되지 않았습니다. 8,499달러에는 배송비와 관세가 포함되지 않아 결제 단계에서 계산됩니다.

## 이 제품이 맞는 사람

Thor 기반 로봇을 바로 시험하려는 팀, 캐리어 보드 설계 없이 카메라 8대와 CAN을 한 번에 받고 싶은 팀이라면 후보입니다. 단일 모델 추론이나 소형 로봇이라면 J6014 또는 더 작은 Jetson 모듈을 먼저 비교하는 편이 비용을 줄입니다. 소비전력 자료 없이 배터리 구동을 확정하는 것은 이른 판단입니다.
