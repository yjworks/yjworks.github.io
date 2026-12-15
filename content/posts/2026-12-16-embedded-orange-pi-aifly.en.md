---
title: "Orange Pi AIFLY: 10.4 TOPS at 5.2W, but only one Ubuntu image"
seoTitle: "Orange Pi AIFLY Specs and Price: Hi3403V100, 10.4 TOPS, 5.2W, From $119 | Drone SBC"
date: 2026-12-16T03:07:29+09:00
slug: "embedded-orange-pi-aifly"
summary: "Orange Pi's AIFLY pairs HiSilicon's Hi3403V100 (10.4 TOPS) with USB-C 5V power for drones and battery cameras. We cover what the 5.2W figure actually measures, the $119 and $179 list prices versus marketplace prices, and the thin OS image situation next to RK3588S boards."
tags: ["SBC", "AI Device", "Global"]
categories: ["Deep Dive"]
cover:
  image: "/images/posts/embedded-orange-pi-aifly.en.png"
  alt: "Cover card: Orange Pi AIFLY, 10.4 TOPS, 5.2W typical power, up to 8GB RAM, 89 by 56 mm"
  relative: false
draft: true
---

Anyone who has put an AI board on a drone or a battery camera asks "how many watts" before "how many TOPS". Orange Pi's AIFLY answers with 5.2W, and the number comes with conditions.

In early December Orange Pi unveiled the AIFLY, an SBC built on HiSilicon's Hi3403V100 and aimed at drones, robots and battery-powered cameras.

| Item | AIFLY |
|---|---|
| SoC | HiSilicon Hi3403V100, 4× Cortex-A55 (1.4GHz) + 500MHz 32-bit MCU |
| AI | 10.4 TOPS (INT8), 4K AI-ISP |
| Memory / storage | 4GB or 8GB LPDDR4X; optional eMMC 5.1 (32–256GB) and SPI flash; microSD; M.2 2280 (PCIe 2.0 x1) |
| Camera / display | Two MIPI CSI-2 (15-pin 2-lane, 30-pin 4-lane), HDMI 2.0, 4-lane MIPI DSI |
| Connectivity / USB | Gigabit Ethernet, Wi-Fi 5, Bluetooth 5.0, 1× USB 3.0, 3× USB 2.0 |
| Expansion | 40-pin GPIO (GPIO, UART, I2C, SPI, PWM, ADC, PCM) |
| Power | USB-C 5V; 5.2W typical at 4K30 video plus 4 TOPS of inference |
| Size / weight | 89 × 56mm, 57.5g |

Sources: [CNX Software (Dec 10)](https://www.cnx-software.com/2026/12/10/orange-pi-aifly-hi3403v100-ai-vision-sbc-targets-drones-robots-battery-powered-camera-applications/), [Notebookcheck (Dec 7)](https://www.notebookcheck.net/New-single-board-computer-challenges-Raspberry-Pi-with-10-4-TOPS-AI-M-2-support-and-drone-focus.1470964.0.html)

> **Not yet disclosed:** maximum power draw, documentation for the MCU core, Korea availability and pricing. We'll update this post when they are.

## 5.2W is a typical figure at 4K30 plus 4 TOPS, not a ceiling

The 5.2W in the spec list CNX Software reproduced is marked "typ." and applies to 4K30 video with 4 TOPS of inference running. It is not the draw with all 10.4 TOPS busy, or with an M.2 SSD and Wi-Fi active. Sizing a battery needs peak current from a datasheet, and that document has not surfaced.

Input is USB-C 5V only, so a drone or robot pack needs a buck converter to 5V. Orange Pi says the MCU can take over real-time work such as flight-control logic, but CNX Software's author expects motor control to stay on a separate controller and could not find documentation for the MCU core.

## Against RK3588S boards, software decides more than the NPU number

CNX Software names Rockchip RK3588S boards (Boardcon Compact3588S, Radxa ROCK 5C) as the alternatives.

| Item | AIFLY | Radxa ROCK 5C |
|---|---|---|
| NPU | 10.4 TOPS (INT8) | 6 TOPS |
| Power input | USB-C 5V | USB-C 5V |
| List price | $119 (4GB), $179 (8GB) | — |

Sources: [CNX Software](https://www.cnx-software.com/2026/12/10/orange-pi-aifly-hi3403v100-ai-vision-sbc-targets-drones-robots-battery-powered-camera-applications/), [Radxa ROCK 5C](https://radxa.com/products/rock5/5c/), [Ameridroid ROCK 5C](https://ameridroid.com/products/radxa-rock-5c-8gb)

TOPS are measured differently by each vendor, so the numbers do not predict speed. Software is where the boards differ. Orange Pi lists Ubuntu 22.04 and OpenHarmony 6.1 LTS, but CNX Software found a single Ubuntu 22.04 (Linux 6.6) image on the download page. Teams used to the many ready images for RK3588-class boards will feel that gap.

## List price and marketplace price differ

Orange Pi's announced prices are $119 for 4GB and $179 for 8GB. AliExpress lists 4GB with 64GB eMMC at $154.50 and 8GB at $214.50; Amazon has an 8GB + 64GB listing without a price yet. CNX Software notes that marketplace prices include fees and accessories and sit above the announced ones.

**No official Korean sales channel has been confirmed.** For now, importing through AliExpress is the route.

## Who it suits

If you are prototyping a 4K, dual-camera inference pipeline under a tight power budget, it is worth a try. If the project needs OS choice and documentation first, waiting for more images and NPU tooling is safer.
