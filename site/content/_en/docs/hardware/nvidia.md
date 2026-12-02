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

## How to open the settings

Open NVIDIA Control Panel from the Start menu. Select **Manage 3D settings → Program Settings**, choose your game and edit its profile instead of applying changes globally. Some settings are also available in NVIDIA App.

If your game is not listed, add the correct game executable. Click Apply after changing a setting. Save its original value so you can restore it later.

## Two useful starting profiles

For competitive play, enable Reflex inside a supported game and compare V-Sync Off. For tear-free gaming on a compatible monitor, enable G-SYNC in the monitor menu and NVIDIA Control Panel → Set up G-SYNC. Test V-Sync with a frame-rate cap below the monitor's maximum refresh rate. Reflex can automatically limit FPS in some configurations; check actual FPS before adding another limiter.

Do not force a global maximum-performance power mode. It can increase idle power consumption and heat. If a specific game has unstable clocks, compare the per-game setting instead.

## DLSS and frame generation

Open the game's graphics menu. If native resolution is too demanding, try DLSS Quality first. Compare image clarity before choosing Balanced or Performance. Frame generation can make movement look smoother, but it does not make the game's underlying simulation run faster. Prefer responsive base FPS for competitive shooters.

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
