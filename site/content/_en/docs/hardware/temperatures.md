---
nav_order: 12
layout: doc
title: "Temperatures and stability"
description: "Check temperatures, throttling, cooling, and system stability before changing performance settings."
lang: en
translation_key: temperatures-stability
permalink: /docs/hardware/temperatures/
last_checked: 2026-11-03
applicable_to: Windows 11, Windows 10 (legacy), NVIDIA, AMD, Intel GPU and CPU
redirect_from:
  - /docs/10-temperatures-stability.html
---

## What to measure

Use a hardware monitor while playing. Record CPU/GPU temperatures, clocks, power, fan speed and thermal-limit flags. Compare against the specifications for your exact component; there is no universal safe temperature chart.

| Symptom | Check |
| --- | --- |
| FPS falls after warm-up | Temperature, clock and power limits |
| High GPU hotspot or temperature | Cooler, airflow and model specifications |
| Crashes or WHEA errors | Restore CPU/GPU/RAM stock settings |
| Sudden shutdown | Stop testing; investigate power and cooling |

## Stability test

After memory tuning, run a memory test and several real games. After CPU/GPU tuning, test both sustained and changing loads. Check Event Viewer → Windows Logs → System for WHEA events. A passed short benchmark does not guarantee stability.

## Cooling

Check fan operation, dust filters and intake/exhaust airflow. On laptops use a hard surface, clear vents and AC power. Shut down and disconnect power before cleaning. Do not open a power supply.

Stop if the component reaches its documented limit, shows persistent thermal protection or shuts down. Restore stock settings and seek qualified service if the issue persists.

## Useful tools

Use HWiNFO for sensors and OCCT for component-specific stability checks. [Instructions and downloads]({{ '/docs/utilities/system-utilities/' | relative_url }}).
