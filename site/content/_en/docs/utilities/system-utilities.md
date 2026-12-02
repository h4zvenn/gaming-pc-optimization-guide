---
nav_order: 30
translation_key: system-tools
title: "Diagnostic tools"
layout: doc
lang: en
description: "Diagnostic utilities for memory, processes, temperatures, frame times and driver latency."
permalink: /docs/utilities/system-utilities/
redirect_from:
  - /docs/tools.html
---

| Tool | Purpose |
| --- | --- |
| Task Manager | Live CPU, GPU, memory and disk load |
| [HWiNFO](https://www.hwinfo.com/) | Temperatures, clocks and limits |
| [PresentMon](https://github.com/GameTechDev/PresentMon) | Frame times and GPU Busy |
| [CapFrameX](https://www.capframex.com/) | Repeatable frame-time captures |
| [RAMMap](https://learn.microsoft.com/en-us/sysinternals/downloads/rammap) | Memory usage categories |
| [Process Explorer](https://learn.microsoft.com/en-us/sysinternals/downloads/process-explorer) | Process details |
| [LatencyMon](https://www.resplendence.com/latencymon) | Investigate driver latency and audio glitches |

Use one measurement tool consistently. Standby memory is reusable cache; it is not automatically a fault. LatencyMon reports system scheduling and driver behavior, not mouse-to-screen latency. Avoid routine memory cleaning or forcing caches to empty.

[PowerShell diagnostics]({{ '/docs/utilities/powershell-diagnostics/' | relative_url }})
