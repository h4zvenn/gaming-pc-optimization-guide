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
