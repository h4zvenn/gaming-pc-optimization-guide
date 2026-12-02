---
nav_order: 28
layout: doc
title: "How to test performance"
description: "How recommendations are tested, what to measure, and how to compare before and after."
lang: en
translation_key: methodology
permalink: /docs/benchmarks/methodology/
redirect_from:
  - /docs/methodology.html
---

## A/B testing

1. Record the game build, Windows and driver versions, hardware, resolution, settings, cap, sync and capture tool.
2. Warm up the same scene. Run at least three captures for configuration A.
3. Change only one setting. Repeat the same route and duration for B.
4. Save the raw frame-time captures, median and range for each configuration.
5. Check temperatures, artifacts, crashes and WHEA events during a longer gaming session.

| Metric | What it tells you |
| --- | --- |
| Average FPS | Overall throughput |
| 1% low / 0.1% low | Slow-frame performance; use the same tool and definition |
| P99 frame time | Near-worst frame duration, in ms |
| GPU Busy | GPU work duration, in ms |
| Input latency | Use suitable measurement hardware or software; subjective feel is not a millisecond measurement |

If the difference is within normal variation, report it as inconclusive. A repeatable gain with instability is not a successful result.

[Benchmark worksheet]({{ '/docs/benchmarks/benchmark-templates/' | relative_url }})

## Useful tools

CapFrameX and PresentMon can capture frame times for repeatable comparisons. [Instructions and downloads]({{ '/docs/utilities/system-utilities/' | relative_url }}).
