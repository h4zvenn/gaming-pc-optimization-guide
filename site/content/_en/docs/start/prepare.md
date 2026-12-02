---
nav_order: 3
layout: doc
title: "Prepare your PC"
lang: en
translation_key: before-you-start
description: "Save your settings and measure current performance before tuning."
permalink: /docs/start/prepare/
last_checked: 2026-11-03
applicable_to: Windows 11, Windows 10 (legacy), NVIDIA, AMD, Intel GPU and CPU
redirect_from:
  - /docs/01-before-you-start.html
---

## Before you change settings

1. Back up important files. Search Windows for **Create a restore point**, enable System Protection for the system drive if needed and create a point. It does not back up personal files.
2. Save your BitLocker recovery key if encryption is enabled before changing firmware, TPM or Secure Boot settings. Record current BIOS settings separately.
3. Open **Settings → System → Display → Advanced display** and select the highest stable refresh rate supported by your display.
4. Check temperatures, cooling, available disk space and system stability. Stop here if the PC crashes at stock settings.

## Record a baseline

Use a built-in benchmark, PresentMon or CapFrameX for frame times and HWiNFO for temperatures.

| Record | Why |
| --- | --- |
| Game, resolution, settings and FPS cap | Reproduce the test |
| Average FPS, 1% lows, frame times | Identify uneven performance |
| CPU/GPU temperatures and clocks | Spot throttling |
| GPU load, RAM and VRAM use | Investigate limits |

Warm up the game, repeat the same scene at least three times and record the median and range. Use the same settings, duration and background workload for comparison.

[Benchmark worksheet and method]({{ '/docs/benchmarks/benchmark-templates/' | relative_url }})

## Next step

[Find what limits performance]({{ '/docs/start/bottleneck/' | relative_url }}) before changing BIOS or Windows settings.

Sources: [Microsoft — System Protection](https://support.microsoft.com/en-us/windows/experience/backup-recovery/system-protection), [Microsoft — refresh rate](https://support.microsoft.com/en-au/windows/hardware/display-graphics/change-the-refresh-rate-on-your-monitor-in-windows).
