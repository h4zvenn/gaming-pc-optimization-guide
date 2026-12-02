---
nav_order: 201
layout: doc
title: "AMD Ryzen and Radeon"
description: "Configure AMD CPU memory profiles, boost limits, Adrenalin, Anti-Lag, FSR, FreeSync, and Smart Access Memory safely."
lang: en
translation_key: hardware-amd
permalink: /docs/hardware/amd/
redirect_from:
  - /docs/hardware/amd.html
  - /docs/hardware/amd-cpu.html
---

## Open AMD Software

Search Start for **AMD Software: Adrenalin Edition**. Open Gaming, select your installed game and look at the graphics options. If the game is missing, add it using the application's game management options. Availability depends on your Radeon model and driver.

Start from the default profile, record existing values and change one feature at a time.

## Ryzen processors

Start with the motherboard's supported defaults. Install the chipset driver, confirm RAM is in the correct slots, and test an EXPO profile separately if supported. Leave PBO and Curve Optimizer at default until there is a measured CPU limit. No universal negative offset is stable on every chip.

## Radeon graphics

Open AMD Software: Adrenalin Edition and select a game profile.

| Option | Starting point |
| --- | --- |
| Anti-Lag | Test in supported games; use integrated latency features when available |
| Radeon Chill / FPS limit | Only if a cap serves your goal |
| FreeSync | Enable on compatible monitor and driver; test sync behavior |
| FSR | Prefer Quality first if GPU-limited |
| Frame generation | Optional for visual smoothness; not a substitute for responsive base FPS |
| GPU tuning | Default until a stable baseline exists |
| Radeon Boost | Off initially; test only if dynamic resolution changes are acceptable |
| Enhanced Sync | Off initially; test separately if sync behavior is unsatisfactory |
| Texture filtering | Default/application controlled |

Do not assume Chill and Anti-Lag can always operate together. Check the installed driver's compatibility information. Anti-Lag 2 requires game integration and compatible hardware; it is not the same as the standard driver feature.

## Competitive or tear-free gaming

For competitive play, start at native resolution with a suitable graphics preset, compare V-Sync off and a sustainable in-game cap, and test the supported latency feature separately.

For tear-free play, enable adaptive sync on the compatible monitor, confirm FreeSync in AMD Software display settings, then choose the correct refresh rate in Windows. Test a cap inside the VRR range and the game's V-Sync behavior. Enhanced Sync is separate and not required for FreeSync. If flicker or black screens appear, return to the last stable refresh rate and sync configuration.

## Verify SAM and performance

Smart Access Memory uses compatible Resizable BAR hardware and firmware. Check its reported status in AMD Software. Do not change boot settings blindly.

Record three comparable runs in the same scene, including FPS, frame times, temperatures and GPU load. If a change causes artifacts, stutter, driver timeouts or crashes, restore the game profile defaults and retest before modifying clocks or voltage.

[AMD drivers](https://www.amd.com/en/support/download/drivers.html) · [Adrenalin graphics options](https://www.amd.com/en/resources/support-articles/faqs/dh3-012.html) · [Ryzen Master documentation](https://docs.amd.com/r/en-US/68886-ryzen-master-user-guide/System?tocId=BVoaYyqzV4ETxI1wzCawqw)

Official reference: [AMD Anti-Lag technology](https://www.amd.com/en/products/software/adrenalin/radeon-software-anti-lag.html).
