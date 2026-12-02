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
