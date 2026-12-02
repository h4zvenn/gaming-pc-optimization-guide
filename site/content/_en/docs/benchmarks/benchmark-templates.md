---
nav_order: 18
layout: doc
title: "Benchmark worksheet"
description: "Measure performance changes with repeatable tests and record results before and after optimization."
lang: en
translation_key: benchmark-templates
permalink: /docs/benchmarks/benchmark-templates/
last_checked: 2026-11-03
applicable_to: Windows 11, Windows 10 (legacy), NVIDIA, AMD, Intel GPU and CPU
redirect_from:
  - /docs/16-benchmark-templates.html
---

[Open the performance worksheet]({{ '/downloads/templates/performance-comparison-template.html' | relative_url }}).

## Test conditions

Record CPU, GPU, RAM, Windows and driver versions, game build, scene, resolution, graphics, FPS cap, V-Sync/VRR, capture duration and tool. Keep them unchanged except for the setting under test.

## Results

| Run | Avg FPS | 1% low | P99 ms | CPU °C | GPU °C |
| --- | --- | --- | --- | --- | --- |
| A1 | | | | | |
| A2 | | | | | |
| A3 | | | | | |
| B1 | | | | | |
| B2 | | | | | |
| B3 | | | | | |

Record the median and range for A and B. Keep raw captures. If needed, add GPU Busy (ms), 0.1% low, clock speeds, power and a separate long-session test.

## Decision

- Keep: repeatable improvement without stability or quality loss.
- Roll back: worse frame times, crashes, WHEA, artifacts or unacceptable temperatures.
- Inconclusive: improvement within normal variation; repeat the test.

[Testing protocol]({{ '/docs/benchmarks/methodology/' | relative_url }})
