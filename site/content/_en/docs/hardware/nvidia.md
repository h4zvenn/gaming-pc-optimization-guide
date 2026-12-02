---
nav_order: 203
layout: doc
title: "NVIDIA graphics settings"
description: "Configure NVIDIA App and Control Panel settings, Reflex, DLSS, G-SYNC, and drivers one game at a time."
lang: en
translation_key: hardware-nvidia
permalink: /docs/hardware/nvidia/
redirect_from:
  - /docs/hardware/nvidia.html
---

## Configure a game profile

Use NVIDIA App or NVIDIA Control Panel. Keep global settings at default and change individual games.

| Option | Starting point |
| --- | --- |
| NVIDIA Reflex | On in supported games; compare Boost if needed |
| Low Latency Mode | Default when using Reflex; test where supported without Reflex |
| Power management | Normal/default; test maximum performance per game if clocks fluctuate |
| Texture filtering | Quality/default |
| G-SYNC | Enable for compatible displays if you want VRR |
| DLSS Super Resolution | Quality first when GPU-limited |
| Frame Generation | Optional for non-latency-critical games, with adequate base FPS |

For tear-free VRR, test G-SYNC with V-Sync and a cap below the upper refresh boundary. For competitive latency without tear-free requirements, compare V-Sync off. Do not use a fixed cap copied from a different monitor.

Check frame times and temperatures; restore profile defaults if a change fails.

[NVIDIA drivers](https://www.nvidia.com/en-us/geforce/drivers/) · [Reflex](https://www.nvidia.com/en-us/geforce/technologies/reflex/) · [Latency guide](https://www.nvidia.com/en-gb/geforce/guides/system-latency-optimization-guide/)
