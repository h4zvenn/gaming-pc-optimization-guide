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

## What is limiting your FPS?

A bottleneck is the component or condition preventing the game from producing frames faster. It can change from one game or scene to another. A CPU and GPU do not have a fixed universal bottleneck percentage.

## 1. Make a repeatable test

Choose a replay, training map or repeatable route. Let the game warm up, then record average FPS, 1% lows, frame times, GPU load, CPU/GPU temperatures and memory use. Use the same monitoring tool for both tests.

Check the game's FPS cap, V-Sync and driver cap. A deliberate frame limit is not a hardware bottleneck. If needed, briefly remove the cap and V-Sync while monitoring temperatures; restore both after the test.

## 2. Change only render resolution

Keep the graphics preset and scene identical. Lower the render scale, or compare 1440p with 1080p, for example. Repeat each test at least three times.

| Result | Likely explanation | What to try |
| --- | --- | --- |
| FPS rises substantially; GPU was heavily loaded | GPU rendering limit | Lower expensive effects or compare supported upscaling |
| FPS barely changes; GPU load is lower | CPU, game engine or frame cap | Check per-core activity, caps and background load |
| FPS falls as the PC heats up | Possible thermal or power limit | Compare clocks, temperatures and cooling |
| Short frame-time spikes | Intermittent stalls | Check recording, memory pressure, shader compilation and storage |

These are clues, not proof. More than one limit can exist.

## 3. Interpret the metrics

Overall CPU use can be low while the game is CPU-limited. Open Task Manager → Performance → CPU, right-click the graph and select logical processors to inspect individual activity. Threads can move between cores, so no single graph proves the limit.

High GPU utilization in a demanding scene together with a clear FPS improvement at lower resolution is stronger evidence of a GPU limit than utilization alone. PresentMon GPU Busy measures GPU work in milliseconds, not a utilization percentage. Compare it with frame time rather than treating it as an FPS score.

At 60 FPS, the average frame interval is about 16.7 ms; at 144 FPS it is about 6.9 ms. Irregular spikes can feel bad even when average FPS is high. Compare the frame-time graph and 1% lows across repeated runs.

## 4. Choose the next action

- **GPU limit:** lower shadows, volumetric effects or ray tracing if enabled. Compare image quality and FPS.
- **CPU limit:** close unnecessary CPU-heavy applications and reduce game settings that affect simulation or draw distance where available. Do not assume a CPU overclock is required.
- **Memory or storage pressure:** look for high memory commitment, sustained disk activity and VRAM pressure during the stutter. Close unused apps and leave the page file system managed.
- **Crashes:** restore stable tuning and inspect Reliability Monitor using `perfmon /rel` before further performance testing.

Save the original settings and keep only changes that improve repeated results.

Further reading: [graphics options]({{ '/docs/graphics/gpu-settings/' | relative_url }}), [temperature checks]({{ '/docs/hardware/temperatures/' | relative_url }}), [benchmark methodology]({{ '/docs/benchmarks/methodology/' | relative_url }}). [PresentMon metric definitions](https://raw.githubusercontent.com/GameTechDev/PresentMon/main/README-ConsoleApplication.md).
