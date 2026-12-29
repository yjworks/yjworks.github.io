---
title: "reComputer J6015 packs 128GB and eight cameras into one $8,499 box"
seoTitle: "Seeed reComputer J6015 vs J6014 Specs and Price: Jetson Thor T5000, 128GB, 19–48V, $8,499"
date: 2026-12-30T03:06:35+09:00
slug: "embedded-seeed-recomputer-j6015"
summary: "Seeed Studio's reComputer J6015 puts a Jetson Thor T5000 module in a robotics-ready box for $8,499. We compare it with the T4000-based J6014 ($5,999) on memory, compute and ports, and look at the 19–48V input and the undisclosed power draw."
tags: ["AI Device", "Robot", "Global"]
categories: ["Deep Dive"]
cover:
  image: "/images/posts/embedded-seeed-recomputer-j6015.en.png"
  alt: "Cover card: reComputer J6015, 2,070 FP4 TFLOPS, 128GB memory, 19–48V input, $8,499"
  relative: false
draft: true
---

Putting Jetson Thor in a robot means more than buying the module: you also design the power stage, CAN, camera inputs and cooling. Seeed Studio's reComputer J6015 is a bet that you would rather buy all of that as one finished box.

CNX Software covered the J6015 on December 21. It pairs a Jetson Thor T5000 module with 128GB of LPDDR5X and a 1TB industrial SSD for $8,499. The J6014 uses the same J601 carrier with a T4000 module and 64GB for $5,999.

| | J6015 | J6014 |
|---|---|---|
| Module | Jetson Thor T5000 | Jetson Thor T4000 |
| AI compute | Up to 2,070 FP4 TFLOPS (sparse) | Up to 1,200 FP4 TFLOPS |
| Memory | 128GB LPDDR5X (256-bit, 273GB/s) | 64GB LPDDR5X |
| Storage | 1TB industrial M.2 SSD | 1TB SSD |
| Price | $8,499 | $5,999 |
| 10GbE / CAN | 4 ports / 4 CAN-FD | 3 ports / 2 CAN (per Unite.AI) |
| Power input | 19–48V DC, XT30 | 19–48V DC |
| Size, weight | 178 × 160 × 98mm, 312g | — |
| Operating temp | -10 to 60°C | — |
| Software | JetPack 7.2 (Ubuntu 24.04) | — |

Sources: [CNX Software (Dec 21)](https://www.cnx-software.com/2026/12/21/recomputer-j6015-a-compact-nvidia-jetson-thor-t5000-edge-ai-box-for-robotics-and-physical-ai/), [Unite.AI](https://unite.ai/seeed-studio-launches-recomputer-j6015-edge-ai-computer-for-robotics), [Seeed blog (Dec 23)](https://www.seeedstudio.com/blog/2026/12/23/recomputer-j6015-nvidia-jetson-thor-robotics-physical-ai/)

> **Not yet disclosed:** power draw and power modes, J6014 size, weight and temperature range, Korea retailers and pricing. We'll update this post when they are.

## 2,070 TFLOPS is the module's peak

Unite.AI points out that 2,070 TFLOPS is the T5000's peak figure, not an application benchmark. On the published numbers alone, the J6015 has about 1.7x the compute and 2x the memory of the J6014 for about 1.4x the price (8,499 / 5,999). If you need to hold a large model or many sensor streams in memory, the memory column decides it. If you run a couple of small models, check whether the J6014 is enough first.

## The 19–48V input ships with a 24V 230W adapter

Power enters through an XT30 connector at 19–48V DC, and the box includes a 24V 230W adapter and cables. For a mobile robot on a 24V or 48V pack, that range avoids a separate step-down stage. But power draw and power modes are not published. 230W is the adapter's rating, not the unit's measured consumption, so battery sizing and cooling remain unconfirmed until someone measures it.

## Eight cameras and four CAN-FD buses on one box

Two FAKRA connectors take up to eight GMSL2 cameras (MAX96712 deserializer). The box also has four CAN-FD interfaces, RS-485 and RS-232/422/485, four 10GbE ports and four USB 3.2 Type-A ports. That fits humanoids and AMRs that gather cameras and motor drives into one computer. Two fan connectors point to an actively cooled design, and 312g is a line item in the weight budget of any small robot.

## Buying from Korea means ordering from Seeed

Seeed's own listing is the sales channel. No Korean retailer or Korean price has been confirmed. The $8,499 does not include shipping or duties, which are calculated at checkout.

## Who this fits

Teams that want to test a Thor-based robot now and skip designing a carrier board will find it a candidate. For single-model inference or small robots, compare the J6014 or a smaller Jetson module first; it can cut cost. Committing to battery operation without power data would be premature.
