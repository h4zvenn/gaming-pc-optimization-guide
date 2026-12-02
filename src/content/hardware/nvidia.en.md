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
| Max Frame Rate | Off when a reliable in-game cap is already used |
| Antialiasing and anisotropic filtering | Application controlled where supported |
| Shader Cache Size | Driver default |
| Vertical sync | Select according to latency or tear-free goal |

## Competitive gaming

For competitive games, compare Reflex On and On + Boost only when supported. Boost can increase power draw. With Reflex active, leave driver Low Latency Mode at default. Without Reflex, test the supported driver option separately. Do not force maximum performance globally. If tearing is acceptable, compare V-Sync off with a sustainable FPS cap or uncapped rendering; keep the setting that gives the best measured response and frame pacing.

## G-SYNC: setup and verification

1. Enable adaptive sync in the monitor menu when supported.
2. Select the intended monitor and refresh rate in Windows.
3. Open NVIDIA Control Panel → Set up G-SYNC, enable the supported display mode and select the intended monitor.
4. Compare driver V-Sync on, game V-Sync off where supported, and a cap below the upper VRR boundary.
5. Check actual FPS before adding another limiter: some Reflex configurations may cap automatically.

For a 144 Hz display, 141 FPS is an illustrative test value, not a universal rule. If flicker or signal loss appears, compare a lower stable refresh rate and test VRR separately.

## DLSS and frame generation

Open the game's graphics menu. If the game supports DLSS Super Resolution and is GPU-limited at native resolution, try Quality first. Compare image clarity before choosing Balanced or Performance. Frame generation can make movement look smoother, but it does not make the game's underlying simulation run faster. Prefer responsive base FPS for competitive shooters.

## Check the result

Compare three runs in the same map or replay with identical game settings. Record average FPS, 1% lows, frame times, GPU load and temperatures. Use in-game latency statistics if available. Restore the original value or game profile defaults if a change worsens stability, image quality or response.

[NVIDIA drivers](https://www.nvidia.com/en-us/geforce/drivers/) · [Reflex](https://www.nvidia.com/en-us/geforce/technologies/reflex/) · [Latency guide](https://www.nvidia.com/en-gb/geforce/guides/system-latency-optimization-guide/)

Official reference: [NVIDIA 3D settings](https://www.nvidia.com/content/Control-Panel-Help/vLatest/en-us/mergedProjects/nv3d/Manage_3D_Settings_%28reference%29.htm).
