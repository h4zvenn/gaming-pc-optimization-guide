---
nav_order: 4
layout: doc
title: "Find the bottleneck"
description: "Use a short repeatable test to identify what is limiting your game."
lang: en
translation_key: find-the-bottleneck
permalink: /docs/start/bottleneck/
last_checked: 2026-11-03
applicable_to: Windows 11, Windows 10 (legacy), NVIDIA, AMD, Intel GPU and CPU
redirect_from:
  - /docs/02-find-the-bottleneck.html
---

## Run a test

Use the same scene and graphics settings. Record FPS, frame times, CPU/GPU load and temperatures, RAM and VRAM use. For a short diagnostic run, temporarily remove the FPS cap and V-Sync only if temperatures and power are safe; restore them afterward.

Lower render resolution and repeat the test without changing other settings.

## Interpret the result

| What you see | Check next |
| --- | --- |
| GPU stays near full load and lower resolution improves FPS | [GPU settings]({{ '/docs/graphics/gpu-settings/' | relative_url }}) |
| Lower resolution barely changes FPS | CPU-heavy settings, background tasks and memory; check [hardware]({{ '/docs/hardware/' | relative_url }}) |
| Frame-time spikes when loading areas | RAM, VRAM, SSD, shaders and background downloads |
| FPS falls as the PC heats up | [Temperatures and clocks]({{ '/docs/hardware/temperatures/' | relative_url }}) |
| Crashes, artifacts, WHEA errors | Restore stock clocks and investigate [stability]({{ '/docs/troubleshooting/diagnose/' | relative_url }}) |

GPU usage alone cannot prove a limit. A game can be CPU-limited even with modest total CPU usage. In PresentMon, GPU Busy measures active GPU work in milliseconds; compare it with frame duration and other metrics, not with a fixed percentage.

## Make one change

For a GPU limit, start with resolution or expensive graphics effects. For a CPU limit, check simulation-heavy settings and background load. For stutters, investigate memory and storage before applying tweaks. Keep the system-managed page file; do not use RAM cleaners.

Repeat the baseline test and retain a change only if performance or stability improves. [Benchmark method]({{ '/docs/benchmarks/methodology/' | relative_url }}).

Source: [PresentMon metric definitions](https://raw.githubusercontent.com/GameTechDev/PresentMon/main/README-ConsoleApplication.md).
