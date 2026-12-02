---
nav_order: 4
layout: doc
title: "Find the performance limit"
description: "Identify the active performance limit with a repeatable test."
lang: en
translation_key: find-the-bottleneck
permalink: /docs/start/bottleneck/
last_checked: 2026-11-03
applicable_to: Windows 11, Windows 10 (legacy), NVIDIA, AMD, Intel GPU and CPU
redirect_from:
  - /docs/02-find-the-bottleneck.html
---

## Test the same scene

Record FPS, frame times, GPU load, CPU/GPU temperatures and memory use. If necessary, briefly remove the FPS cap and V-Sync while monitoring temperatures. Restore both settings afterward.

Lower the render resolution without changing other settings and repeat the test.

| Result | Next step |
| --- | --- |
| FPS increases and GPU load was high | [Graphics settings]({{ '/docs/graphics/gpu-settings/' | relative_url }}) |
| FPS barely changes | Check CPU limits, RAM, frame caps and background load |
| Frame-time spikes | Check RAM, VRAM, storage and shader compilation |
| FPS falls as temperatures rise | [Cooling and clocks]({{ '/docs/hardware/temperatures/' | relative_url }}) |
| Crashes or hardware errors | Restore stock settings and [diagnose]({{ '/docs/troubleshooting/diagnose/' | relative_url }}) |

Overall CPU utilization can be low while the game is CPU-limited. PresentMon GPU Busy measures GPU work in milliseconds, not a utilization percentage. Compare multiple metrics before drawing a conclusion.

[Testing method]({{ '/docs/benchmarks/methodology/' | relative_url }}) · [PresentMon metric definitions](https://raw.githubusercontent.com/GameTechDev/PresentMon/main/README-ConsoleApplication.md)
