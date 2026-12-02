---
nav_order: 8
layout: doc
title: "Graphics, FPS and synchronization"
description: "Configure NVIDIA, AMD, and Intel graphics settings for performance, latency, and visual quality."
lang: en
translation_key: gpu-settings
permalink: /docs/graphics/gpu-settings/
last_checked: 2026-11-03
applicable_to: Windows 11, Windows 10 (legacy), NVIDIA, AMD, Intel GPU and CPU
redirect_from:
  - /docs/06-gpu-settings.html
---

## Which settings affect FPS?

Open the video or graphics menu in your game. Start at the native resolution of your monitor. If performance is low, reduce expensive effects such as ray tracing, shadows and reflections first. Texture quality mainly affects memory use; reducing it is useful when your graphics card runs short of VRAM.

For example, if 2560×1440 is too demanding, compare a supported quality upscaler or a lower render scale. The picture may become less sharp. If lowering resolution barely changes FPS, look for a CPU limit rather than continuing to reduce graphics.

## Why limit FPS?

A cap can reduce power consumption and make performance more consistent. Try a value your PC can maintain in the demanding parts of a game. For example, compare uncapped FPS with a sustainable cap of 120 if your game generally stays above 120 FPS. This is an example, not a universal target.

V-Sync prevents tearing but may add latency. VRR (G-SYNC or FreeSync) allows a compatible monitor to adjust its refresh rate to frame delivery. Choose the setup that suits your priorities, and test it in your game.

## Choose your target

| Goal | Start with |
| --- | --- |
| Competitive latency | In-game latency feature; compare V-Sync off |
| Smooth image without tearing | Supported VRR, appropriate V-Sync and FPS limit |
| Higher GPU-limited FPS | Lower render resolution, ray tracing and heavy effects |
| VRAM-related stutter | Reduce textures and other memory-heavy options |

Use native display resolution as a baseline. Lower render scale or use a supported upscaler if the GPU is the limit. Frame generation increases displayed frames, not the underlying simulation rate.

## FPS cap

Choose a value based on measured frame times and monitor behavior. For VRR, stay below the upper refresh boundary when aiming for tear-free output. Prefer a reliable in-game limiter; compare alternatives if it performs poorly.

## Driver profiles

[NVIDIA]({{ '/docs/hardware/nvidia/' | relative_url }}) · [AMD]({{ '/docs/hardware/amd/' | relative_url }}) · [Intel]({{ '/docs/hardware/intel/' | relative_url }})

Compare the same scene after changing one option. Restore it if latency, image quality or stability becomes worse.
