---
nav_order: 7
layout: doc
title: "Windows 11 gaming settings"
description: "Review Windows 11 settings for gaming, display, background activity, and power; not every option applies to Windows 10."
lang: en
translation_key: windows-11
permalink: /docs/windows/windows-11/
redirect_from:
  - /docs/05-windows-11.html
---

## Settings worth checking

| Setting | Recommended starting point |
| --- | --- |
| Gaming → Game Mode | On |
| System → Display → Advanced display | Highest stable supported refresh rate |
| System → Display → Graphics | Choose high-performance GPU per game on hybrid systems |
| Graphics → Optimizations for windowed games | On for compatible DX10/DX11 games; test if issues occur |
| Hardware-accelerated GPU scheduling | Keep current default; compare only when troubleshooting |
| Power mode | Balanced on desktops; choose a supported performance mode on AC for laptops |
| Gaming → Captures | Turn off background recording if unused |

Menu names and availability vary with Windows build and hardware.

## Fix actual background load

Open Task Manager during a slowdown. Check CPU, GPU, disk and memory usage. Disable unused startup applications, not Windows services. Keep security, updates and the system-managed page file enabled.

## Test

Compare the same game scene before and after each change. If a setting causes freezes or worse frame times, restore it. Do not copy registry, timer or scheduler tweaks from another PC.

[Graphics settings]({{ '/docs/graphics/gpu-settings/' | relative_url }}) · [Benchmark method]({{ '/docs/benchmarks/methodology/' | relative_url }})

Sources: [Microsoft — windowed games](https://support.microsoft.com/en-au/windows/hardware/display-graphics/optimizations-for-windowed-games-in-windows-11), [Microsoft — display refresh rate](https://support.microsoft.com/en-us/windows/hardware/display-graphics/change-the-refresh-rate-on-your-monitor-in-windows).
