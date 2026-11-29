---
title: "Banana Pi's BPI-M2C Puts 5G on a $239 Board, but the BSP Isn't Done"
seoTitle: "Banana Pi BPI-M2C Specs and Price: Unisoc UIS7885, 5G, 8 TOPS NPU, $239"
date: 2026-11-30T04:42:22+09:00
slug: "embedded-banana-pi-bpi-m2c"
summary: "Banana Pi is taking orders for the BPI-M2C: a Unisoc UIS7885 board with 4GB RAM, 128GB eMMC, a 5G modem and an 8 TOPS NPU for $239. We set it against Raspberry Pi 5 pricing and list what to check before putting it in field equipment."
tags: ["SBC", "Global"]
categories: ["Deep Dive"]
cover:
  image: "/images/posts/embedded-banana-pi-bpi-m2c.en.png"
  alt: "Cover card: Banana Pi BPI-M2C $239, 8 cores, 4GB RAM, 8 TOPS NPU"
  relative: false
draft: false
reviewed: "2026-11-30"
reviewNote: "Figures checked before publishing."
---

Anyone who has bolted a cellular modem onto a Raspberry Pi 5 to get a SIM slot will see the appeal of a board that ships with 5G on an 85 × 56 mm footprint.

Banana Pi began taking direct orders for the BPI-M2C in late November. It uses the Unisoc UIS7885 and costs $239.

| Item | BPI-M2C |
|---|---|
| SoC | Unisoc UIS7885: four Cortex-A76 (one at 2.7 GHz) and four A55 |
| Memory / storage | 4GB LPDDR4X, 128GB eMMC, microSD |
| NPU | 8 TOPS |
| Wireless | 5G/4G/3G/2G (nano-SIM), GNSS, Wi-Fi 5, Bluetooth 5.0 |
| Wired / I/O | Gigabit Ethernet (PoE needs an external module), 4× USB 2.0, 1080p HDMI, MIPI-DSI and CSI, 40-pin GPIO |
| Size | 85 × 56 mm |
| Price | $239 |

Sources: [Notebookcheck (Nov 28)](https://www.notebookcheck.net/New-Raspberry-Pi-alternative-launches-with-eMMC-storage-an-NPU-and-Wi-Fi.1462317.0.html), [FOSSWire](https://fosswire.org/news/banana-pi-launches-bpi-m2c-sbc-with-unisoc-8-core-soc-and-in)

> **Not yet disclosed:** input voltage and power draw, Korean retailers and pricing. We'll update this post when an official datasheet appears.

## At this price you're buying radio and NPU, not RAM

Raspberry Pi prices have climbed with memory costs. The 16GB Pi 5 went from $305 to $385 on November 2, and the 8GB board is reported at $175–$180 depending on the source. The M2C has only 4GB, and Notebookcheck says that suits image recognition better than local LLMs. Read $239 as the price of a 5G modem, eMMC and an 8 TOPS NPU on one board.

Sources: [TechBriefly](https://techbriefly.com/2026/11/09/raspberry-pi-5-16gb-price-rises-to-385-amid-memory-shortages/), [OMG! Ubuntu](https://www.omgubuntu.co.uk/2026/11/raspberry-pi-5-price-goes-up-and-up)

## Two things to check before it goes into field equipment

First, power. Neither report gives an input voltage, so don't wire it to a battery or a 24V rail without a datasheet. Second, software. FOSSWire says Banana Pi has not released all the promised OS images, and the board support package for custom Linux builds is incomplete. If you plan production, wait for both. If you only want to test the 5G modem and NPU, ordering now is reasonable.
