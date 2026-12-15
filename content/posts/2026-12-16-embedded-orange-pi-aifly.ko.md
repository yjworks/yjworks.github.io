---
title: "오렌지파이 AIFLY, 5.2W에 10.4TOPS지만 이미지는 우분투 하나뿐"
seoTitle: "오렌지파이 AIFLY 스펙·가격: Hi3403V100 10.4TOPS·5.2W·$119부터 | 드론·로봇 SBC"
date: 2026-12-16T03:07:29+09:00
slug: "embedded-orange-pi-aifly"
summary: "오렌지파이가 HiSilicon Hi3403V100에 10.4TOPS NPU를 올린 SBC AIFLY를 공개했습니다. 5.2W 소비전력의 조건, 4GB 119달러·8GB 179달러 공식 가격과 판매처 가격 차이, 지금 받을 수 있는 OS 이미지의 한계를 RK3588S 보드와 나란히 정리했습니다."
tags: ["SBC", "AI Device", "Global"]
categories: ["Deep Dive"]
cover:
  image: "/images/posts/embedded-orange-pi-aifly.ko.png"
  alt: "커버 카드: 오렌지파이 AIFLY 10.4TOPS, 소비전력 5.2W, 메모리 최대 8GB, 크기 89×56mm"
  relative: false
draft: true
---

배터리로 도는 드론이나 카메라에 AI 보드를 올려 본 사람은 TOPS보다 먼저 "몇 와트냐"를 묻습니다. 오렌지파이 AIFLY는 그 질문에 5.2W라는 숫자를 내놓았는데, 조건이 붙어 있습니다.

오렌지파이가 12월 초 HiSilicon Hi3403V100 기반 SBC AIFLY를 공개했습니다. 드론, 로봇, 배터리 카메라를 겨냥한 보드입니다.

| 항목 | AIFLY |
|---|---|
| SoC | HiSilicon Hi3403V100, Cortex-A55 4개(1.4GHz) + 500MHz 32비트 MCU |
| AI | 10.4 TOPS(INT8), 4K AI-ISP |
| 메모리·저장 | LPDDR4X 4GB 또는 8GB, 선택형 eMMC 5.1(32~256GB)·SPI 플래시, microSD, M.2 2280(PCIe 2.0 x1) |
| 카메라·화면 | MIPI CSI-2 두 개(15핀 2레인, 30핀 4레인), HDMI 2.0, MIPI DSI 4레인 |
| 유선·무선·USB | 기가비트 이더넷, Wi-Fi 5, 블루투스 5.0, USB 3.0 1개, USB 2.0 3개 |
| 확장 | 40핀 GPIO(GPIO·UART·I2C·SPI·PWM·ADC·PCM) |
| 전원 | USB-C 5V, 4K30 영상 + 4TOPS 연산 시 일반 5.2W |
| 크기·무게 | 89 × 56mm, 57.5g |

출처: [CNX Software(12월 10일)](https://www.cnx-software.com/2026/12/10/orange-pi-aifly-hi3403v100-ai-vision-sbc-targets-drones-robots-battery-powered-camera-applications/), [Notebookcheck(12월 7일)](https://www.notebookcheck.net/New-single-board-computer-challenges-Raspberry-Pi-with-10-4-TOPS-AI-M-2-support-and-drone-focus.1470964.0.html)

> **아직 공개되지 않은 것:** 최대 소비전력, MCU 코어의 문서, 국내 판매처와 국내 가격. 공식 자료가 나오면 이 글을 고칩니다.

## 5.2W는 최대값이 아니라 4K30 영상과 4TOPS를 돌릴 때의 일반값입니다

CNX Software가 옮긴 사양표의 5.2W는 "typ." 표기이고, 조건은 4K30 영상 처리에 4TOPS 연산을 돌리는 경우입니다. 10.4TOPS를 다 쓰거나 M.2 SSD와 Wi-Fi를 함께 쓸 때의 값은 아닙니다. 배터리 용량을 계산하려면 이 값이 아니라 최대 전류를 데이터시트로 확인해야 하는데, 그 문서는 아직 보이지 않습니다.

입력은 USB-C 5V뿐이라 드론이나 로봇의 배터리 전압에서 5V로 낮추는 변환 회로를 따로 둬야 합니다. 오렌지파이는 500MHz MCU가 비행 제어 같은 실시간 작업을 덜어 줄 수 있다고 설명하지만, CNX Software 필자는 모터 제어는 별도 컨트롤러가 맡을 것으로 봤고 MCU 코어 문서도 찾지 못했다고 적었습니다.

## RK3588S 보드와 놓으면 NPU 숫자보다 소프트웨어가 갈립니다

CNX Software는 대안으로 Rockchip RK3588S 보드(보드콘 Compact3588S, 라드사 ROCK 5C)를 꼽았습니다.

| 항목 | AIFLY | 라드사 ROCK 5C |
|---|---|---|
| NPU | 10.4 TOPS(INT8) | 6 TOPS |
| 전원 입력 | USB-C 5V | USB-C 5V |
| 공식 가격 | 4GB 119달러, 8GB 179달러 | — |

출처: [CNX Software](https://www.cnx-software.com/2026/12/10/orange-pi-aifly-hi3403v100-ai-vision-sbc-targets-drones-robots-battery-powered-camera-applications/), [라드사 ROCK 5C](https://radxa.com/products/rock5/5c/), [Ameridroid ROCK 5C](https://ameridroid.com/products/radxa-rock-5c-8gb)

TOPS는 제조사마다 측정 방식이 달라 숫자만으로 속도를 비교할 수 없습니다. 실제로 갈리는 쪽은 소프트웨어입니다. 오렌지파이는 우분투 22.04와 오픈하모니 6.1 LTS를 지원 OS로 적었지만, 내려받기 페이지에는 우분투 22.04(리눅스 6.6) 이미지 하나뿐이라고 CNX Software가 확인했습니다. RK3588 계열처럼 여러 배포판 이미지가 이미 나와 있는 보드를 쓰던 팀이라면 이 차이가 큽니다.

## 가격은 공식과 판매처가 다릅니다

오렌지파이가 밝힌 가격은 4GB 119달러, 8GB 179달러입니다. 알리익스프레스에는 4GB에 64GB eMMC를 붙인 구성이 154.50달러, 8GB 구성이 214.50달러로 올라와 있고, 아마존은 8GB + 64GB 구성이 등록됐지만 가격이 아직 없습니다. 판매처 가격에는 수수료와 부속이 포함돼 있어 공식 가격보다 높다는 점을 CNX Software가 지적했습니다.

**한국에서는 정식 판매 정보가 확인되지 않았습니다.** 현재로선 알리익스프레스 같은 직구가 경로입니다.

## 이 보드가 맞는 사람

4K 영상과 스테레오 카메라 두 대를 받아 소비전력을 아껴 가며 추론하는 시제품을 만든다면 시험해 볼 만합니다. 반대로 OS 선택지와 문서가 먼저인 양산 과제라면, 이미지와 NPU 개발 도구가 더 나올 때까지 기다리는 쪽이 안전합니다.
