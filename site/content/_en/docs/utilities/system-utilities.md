---
nav_order: 30
translation_key: system-tools
title: "PC tools and diagnostics"
layout: doc
lang: en
description: "Official tools for monitoring, FPS capture, stability and maintenance."
permalink: /docs/utilities/system-utilities/
redirect_from:
  - /docs/tools.html
---

You do not need to install every tool. Choose one for your problem. This is a library of official downloads, not an FPS-gain ranking.

## Quick picks

| Problem | Tool |
| --- | --- |
| Stutter and low FPS | CapFrameX / PresentMon |
| Heat and noise | HWiNFO |
| PC specifications | CPU-Z / GPU-Z |
| Crashes after tuning | OCCT |
| Slow storage | CrystalDiskInfo |
| Audio crackles | LatencyMon |
| Unwanted startup apps | Autoruns |

## Monitoring and measurements

### HWiNFO

Temperatures, clocks and limits. Open Sensors-only, reset Min/Max and play. Review CPU/GPU temperatures, effective clocks and thermal-limit flags. Log sensors if the problem is intermittent.

[Official download / documentation](https://www.hwinfo.com/)

### CPU-Z

CPU, motherboard and RAM. Check CPU, Mainboard, Memory and SPD. For DDR, multiply DRAM Frequency by two to estimate the transfer rate. SPD lists available profiles, not necessarily the active configuration.

[Official download / documentation](https://www.cpuid.com/softwares/cpu-z.html)

### GPU-Z

GPU specifications and PCIe. Check Graphics Card and Sensors. PCIe can downshift at idle; compare the loaded link with the hardware specifications, not an arbitrary x16 target.

[Official download / documentation](https://www.techpowerup.com/download/techpowerup-gpu-z/)

### MSI Afterburner + RTSS

In-game FPS and temperatures. In Settings → Monitoring, select framerate, frametime, temperatures and GPU usage. Enable Show in On-Screen Display for each item. Leave clocks and voltage at default. Disable the overlay if a game blocks it or stutters.

[Authorized download source — Guru3D](https://www.guru3d.com/download/msi-afterburner-beta-download/) — prefer the final stable build unless you need a beta feature. MSI also distributes the software on its own website.

### CapFrameX

Compare gaming performance. Select the game process and capture hotkey. Warm up a scene and capture at least three matching runs. Compare median FPS and frame-time graphs. Avoid competing PresentMon capture services.

[Official download / documentation](https://github.com/CXWorld/CapFrameX)

### PresentMon

Frame times and GPU Busy. Capture the same game scene before and after a change; save the results. GPU Busy measures GPU work duration in milliseconds, not a usage percentage.

[Official download / documentation](https://github.com/GameTechDev/PresentMon)

### OCCT

Hardware stability testing. Start with a short component-specific test at stock settings. Monitor temperatures and errors; stop at documented thermal limits or instability. Confirm with longer tests and actual games.

[Official download / documentation](https://www.ocbase.com/occt-personal-use)

### CrystalDiskInfo

SSD/HDD health. Select the drive and check health, temperatures and SMART/NVMe information. Back up files promptly if warnings appear. A health percentage does not guarantee reliability.

[Official download / documentation](https://crystalmark.info/en/download/)

### CrystalDiskMark

Storage speed testing. Select the correct drive and run a small benchmark with default settings. Compare like-for-like results. Avoid repeated unnecessary writes on an SSD; disk speed does not directly translate to FPS.

[Official download / documentation](https://crystalmark.info/en/download/)

### LatencyMon

Driver delays and audio glitches. Capture while reproducing the symptom. Check Drivers for high ISR/DPC execution times. Investigate the responsible driver before changing anything. This does not measure mouse-to-screen latency.

[Official download / documentation](https://www.resplendence.com/latencymon)

### RAMMap

Memory analysis. Open Use Counts and Processes. Standby memory is reusable cache; low Free alone is normal. Check memory pressure during stutters. Do not routinely empty the cache.

[Official download / documentation](https://learn.microsoft.com/en-us/sysinternals/downloads/rammap)

### Process Explorer

Inspect processes. Find the busy process, check its properties and publisher, then identify the application. Do not terminate unfamiliar system processes.

[Official download / documentation](https://learn.microsoft.com/en-us/sysinternals/downloads/process-explorer)

### Autoruns

Startup entries. Use Hide Signed Microsoft Entries to focus on third-party entries. Investigate unfamiliar items. Uncheck a known unnecessary item instead of deleting it so you can restore it later.

[Official download / documentation](https://learn.microsoft.com/en-us/sysinternals/downloads/autoruns/)

## Optional tuning and maintenance

These tools can change system or hardware settings. Use only the function you need.

### Process Lasso

Process rules. Observe first. Change only a specific rule that addresses a measured issue. Avoid Realtime priority and universal affinity presets. Remove the added rule if performance worsens.

[Official download / documentation](https://bitsum.com/apps/process-lasso/docs/getting-started/setup-guide/)

### Fan Control

Fan curves. Identify supported fans and sensors. Check actual fan response and cooling under load. Keep hardware protections active and avoid competing controllers.

[Official download / documentation](https://github.com/Rem0o/FanControl.Releases)

### DDU

Graphics-driver removal. Use only when normal reinstall or rollback fails. Download the compatible replacement driver first, save files and recovery keys, and follow the developer's Safe Mode instructions. Reinstall afterward.

[Official download / documentation](https://www.wagnardsoft.com/)

### Mem Reduct

Memory monitoring and cleaning. Use monitoring by default and leave automatic reduction off. Cache cleaning can cause additional disk reads and does not add RAM.

[Official download / documentation](https://github.com/henrypp/memreduct)

[Optimizers and GitHub projects]({{ '/docs/utilities/optimization-tools/' | relative_url }}) · [How to measure FPS]({{ '/docs/benchmarks/methodology/' | relative_url }})
