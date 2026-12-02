---
nav_order: 104
layout: doc
title: "VALORANT"
description: "VALORANT settings, Vanguard compatibility, latency, and competitive performance guidance."
lang: en
translation_key: game-valorant
permalink: /docs/games/valorant/
redirect_from:
  - /docs/games/valorant.html
---

## Video settings

| Setting | Competitive starting point |
| --- | --- |
| Display mode | Fullscreen; compare borderless if necessary |
| Resolution | Native; lower only if GPU-limited or preferred |
| Multithreaded Rendering | On if available |
| Material, Detail and UI Quality | Low |
| Texture Quality | Low or Medium, depending on VRAM |
| V-Sync | Off for latency-first play; configure separately for tear-free VRR |
| NVIDIA Reflex | On; compare On + Boost |
| Anti-Aliasing | None or MSAA 2x; compare clarity and FPS |
| Bloom, Distortion, Vignette, Cast Shadows | Off if unnecessary |

These are starting points, not measured optimal values for every PC. Raw Input Buffer was removed from the settings menu in patch 11.06; do not look for an old toggle.

## FPS and diagnostics

Enable Client FPS, Total Frame Time, CPU Game Time, GPU Render Time, Network RTT and Packet Loss under Video → Stats where available. Choose an FPS limit from repeatable measurements; unlimited FPS is not mandatory.

Test in the Range and a real match. If only network metrics spike, investigate the connection rather than lowering graphics. Keep Vanguard enabled; follow Riot's requirements for TPM and Secure Boot.

[Riot patch 11.06](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-11-06/) · [Riot support](https://support-valorant.riotgames.com/)
