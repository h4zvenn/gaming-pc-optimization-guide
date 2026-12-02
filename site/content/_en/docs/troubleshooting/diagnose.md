---
nav_order: 17
layout: doc
title: "Diagnose gaming problems"
description: "Structured troubleshooting paths for crashes, freezes, network issues, and unstable performance."
lang: en
translation_key: troubleshooting-decision-trees
permalink: /docs/troubleshooting/diagnose/
last_checked: 2026-11-03
applicable_to: Windows 11, Windows 10 (legacy), NVIDIA, AMD, Intel GPU and CPU
redirect_from:
  - /docs/15-troubleshooting-decision-trees.html
---

## The game was fine yesterday — what changed?

Think about the last Windows update, graphics driver, game patch, monitor setting or hardware adjustment. Restore the last setting you changed before trying new tweaks.

## Check for crashes

Press **Win + R**, enter `perfmon /rel` and open Reliability Monitor. Select the day when the game crashed and look for the application or Windows failure details. This gives you a clue, not always the root cause.

If you changed BIOS memory profiles or CPU/GPU tuning recently, return to your known stable settings. If the PC shuts down suddenly, stop repeated stress tests until cooling and power are checked.

## Check stutters without reinstalling Windows

Test one game with background recording off, downloads paused and the original graphics profile. Check temperatures and frame times during the problem. If the issue only affects one game, verify its files through its launcher and check official support for known issues.

## Start with the symptom

| Problem | First action | Next guide |
| --- | --- | --- |
| Low FPS | Compare lower render resolution | [Find the bottleneck]({{ '/docs/start/bottleneck/' | relative_url }}) |
| Stutter | Record frame times and memory use | [Graphics]({{ '/docs/graphics/gpu-settings/' | relative_url }}) |
| FPS falls over time | Check clocks and temperatures | [Stability]({{ '/docs/hardware/temperatures/' | relative_url }}) |
| Crashes or black screens | Restore stock tuning and stable refresh rate | [Drivers]({{ '/docs/windows/drivers/' | relative_url }}) |
| High ping / loss | Test Ethernet and pause transfers | [Network]({{ '/docs/network/ping-wifi/' | relative_url }}) |

## If the issue began after a change

Undo that change first. Check game updates, driver versions and event logs. Verify game files through the launcher before reinstalling.

If the entire PC restarts or shows hardware errors, stop performance tuning and investigate cooling, power and stock stability. Do not disable security or run cleanup scripts to hide symptoms.

Record a reproducible scenario and keep only changes that improve it.

## Useful tools

Use CapFrameX to capture stutter and HWiNFO to check temperatures. [Instructions and downloads]({{ '/docs/utilities/system-utilities/' | relative_url }}).
