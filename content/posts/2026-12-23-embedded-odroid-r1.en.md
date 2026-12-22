---
title: "ODROID R1 brings four A78 cores and 7.5–15.5V input, with the NPU still dark"
seoTitle: "ODROID R1 Specs and Price: Realtek RTD1501 Cortex-A78, 2.5GbE, NVMe, From $92"
date: 2026-12-23T03:06:52+09:00
slug: "embedded-odroid-r1"
summary: "Hardkernel's ODROID R1 pairs Realtek's RTD1501 (four Cortex-A78 cores) with 2.5GbE and an NVMe slot. We cover the 7.5–15.5V input, 10.3W load draw, conflicting 2GB prices, and the NPU that appears only in a block diagram."
tags: ["SBC", "Global"]
categories: ["Deep Dive"]
cover:
  image: "/images/posts/embedded-odroid-r1.en.png"
  alt: "Cover card: ODROID R1, four Cortex-A78 cores at 2.0GHz, 7.5–15.5V input, 10.3W under load, 2GB from $92"
  relative: false
draft: true
---

Add NVMe and 2.5GbE to an SBC and most people think of RK3588 boards or the Raspberry Pi 5. Hardkernel's ODROID R1 takes that slot with a less familiar chip, Realtek's RTD1501.

Hardkernel put the R1 on its online store around December 17. It uses four Cortex-A78 cores (2.0GHz stock, up to 2.3GHz by user setting), a Mali-G310 GPU and 2GB or 4GB of LPDDR5.

| Item | ODROID R1 |
|---|---|
| SoC | Realtek RTD1501, 4× Cortex-A78 |
| GPU / video | Mali-G310 V5; 4K AV1, H.265, H.264, VP9 decode; 4K H.265, H.264 encode |
| Memory | 2GB or 4GB LPDDR5 (32-bit) |
| Storage | M.2 M-key (PCIe 3.0 x1), eMMC module socket (16–256GB), 8MB SPI flash, no microSD |
| Network / USB | 2.5GbE, 2× USB 3.0, 2× USB 2.0, no wireless |
| Expansion | 40-pin and 14-pin GPIO (3.3V; I2C, SPI, I2S, UART, PWM, ADC) |
| Power | 7.5–15.5V DC barrel jack (12V/2A recommended); about 3.1W idle, about 10.3W under CPU load |
| Size | 90 × 71 × 26mm with cooler, 75g |
| OS | Ubuntu 26.04.1, Android 16 (Linux 6.6 base) |

Sources: [CNX Software (Dec 17)](https://www.cnx-software.com/2026/12/17/odroid-r1-sbc-features-realtek-rtd1501-quad-core-cortex-a78-4k-multimedia-soc-up-to-4gb-lpddr5/), [The Gadgeteer (Dec 20)](https://the-gadgeteer.com/2026/12/20/odroid-r1-single-board-computer/)

> **Not yet disclosed:** whether the NPU is supported, direct benchmarks against the Raspberry Pi 5 or RK3588 boards, and Korean retailers and prices. We'll update this post when they are.

## Power comes from a 7.5–15.5V barrel jack, not 5V USB-C

For teams wiring a board to a battery or robot supply, the input range is the news. A 12V-class rail can feed it without a buck converter to 5V. The 10.3W figure was measured with stress-ng on an Ubuntu desktop. Hardkernel says there was no throttling even at the 2.3GHz overclock, but that is a vendor test and thermals inside an enclosure are unconfirmed.

## The 3 TOPS NPU exists only in a block diagram

CNX Software notes the RTD1501 block diagram shows a 3 TOPS NPU and a HiFi4 DSP, but Hardkernel mentions neither, so they may be unsupported for now. For edge AI, assume CPU and the Mali-G310 GPU (OpenCL 2.0) are what you get.

## The 2GB price is reported as $92 and $85

CNX Software lists $92 for 2GB and $125 for 4GB on Hardkernel's store. The Gadgeteer lists $85 for 2GB. Pricing may vary by destination, so check Hardkernel's page before ordering. eMMC and the power adapter are extra. **No Korean sales information has been confirmed**; ordering from Hardkernel is the only route we know of.

## Who it fits

It's a candidate for a 12V NVMe-booting prototype, 4K video playback or encoding, and wired-only equipment. Hardkernel says the R1 beats the older ODROID N2+ (octa-core A73/A55) and C5 (quad A55) in CPU performance and memory bandwidth, but the numbers are published only as an image. The claim that it outperforms the Raspberry Pi 5 or RK3588 boards has no measurements behind it yet.
