---
nav_order: 19
layout: doc
title: "Starting settings by hardware"
description: "Reference starting points for common NVIDIA, AMD, and Intel gaming PC configurations."
lang: en
translation_key: common-builds-quick-cards
permalink: /docs/hardware/build-examples/
redirect_from:
  - /docs/17-common-builds-quick-cards.html
---

Choose the platform you actually use. These are configuration starting points, not benchmarked builds or universal presets.

| Platform | First checks |
| --- | --- |
| Ryzen + GeForce | Chipset driver, stable memory, per-game Reflex and GPU profile |
| Ryzen + Radeon | Chipset driver, stable memory, Smart Access Memory if supported, Adrenalin profile |
| Intel Core + GeForce | Supported Intel power limits, memory stability, NVIDIA game profile |
| Intel Core + Arc | Supported firmware, Resizable BAR, Arc graphics driver |
| Integrated graphics | Shared memory capacity, render scale, graphics quality |
| Gaming laptop | AC power, cooling and correct GPU selection |

Do not copy voltages, power limits or FPS caps from another build. Select your [hardware guide]({{ '/docs/hardware/' | relative_url }}) and [measure the result]({{ '/docs/benchmarks/methodology/' | relative_url }}).
