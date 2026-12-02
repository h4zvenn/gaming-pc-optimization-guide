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

## Where to start

Launch VALORANT, open Settings → Video → General and choose the correct monitor, resolution and display mode. Under Graphics Quality, use the table below as your starting point. Leave your mouse sensitivity alone while testing performance.

If you have a strong PC, you do not need to use the lowest possible resolution. Choose a picture that lets you see opponents clearly.

## If the game still feels slow

In Video → Stats, display Client FPS and frame-time metrics as text or graphs. Walk the same route in the practice range and then play a match. If mouse movement causes spikes, temporarily lower high mouse polling rates and compare. If the game freezes after Alt+Tab, compare fullscreen and borderless modes rather than changing the registry.

If a Vanguard error appears, read its error code in Riot's support center. Do not disable the anti-cheat or change TPM/Secure Boot blindly.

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
