---
nav_order: 201
layout: doc
title: "AMD Ryzen and Radeon"
description: "Configure AMD CPU memory profiles, boost limits, Adrenalin, Anti-Lag, FSR, FreeSync, and Smart Access Memory safely."
lang: en
translation_key: hardware-amd
permalink: /docs/hardware/amd/
redirect_from:
  - /docs/hardware/amd.html
  - /docs/hardware/amd-cpu.html
---

## Open AMD Software

Search Start for **AMD Software: Adrenalin Edition**. Open Gaming, select your installed game and look at the graphics options. If the game is missing, add it using the application's game management options. Availability depends on your Radeon model and driver.

Start from the default profile rather than enabling every feature. If you want less input delay, test Anti-Lag in a supported game. If you want a smoother picture without tearing, check that FreeSync is enabled on your compatible monitor and in AMD Software. For more FPS, use FSR inside the game if it supports it.

You can return to the default game profile if you notice stutter or other problems.

## Ryzen processors

Start with the motherboard's supported defaults. Install the chipset driver, confirm RAM is in the correct slots, and test an EXPO profile separately if supported. Leave PBO and Curve Optimizer at default until there is a measured CPU limit. No universal negative offset is stable on every chip.

## Radeon graphics

Open AMD Software: Adrenalin Edition and select a game profile.

| Option | Starting point |
| --- | --- |
| Anti-Lag | Test in supported games; use integrated latency features when available |
| Radeon Chill / FPS limit | Only if a cap serves your goal |
| FreeSync | Enable on compatible monitor and driver; test sync behavior |
| FSR | Prefer Quality first if GPU-limited |
| Frame generation | Optional for visual smoothness; not a substitute for responsive base FPS |
| GPU tuning | Default until a stable baseline exists |

Use Smart Access Memory when supported. Do not stack latency or frame-rate features without testing compatibility. Restore the game profile if problems appear.

[AMD drivers](https://www.amd.com/en/support/download/drivers.html) · [Adrenalin graphics options](https://www.amd.com/en/resources/support-articles/faqs/dh3-012.html) · [Ryzen Master documentation](https://docs.amd.com/r/en-US/68886-ryzen-master-user-guide/System?tocId=BVoaYyqzV4ETxI1wzCawqw)
