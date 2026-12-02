---
nav_order: 3
layout: doc
title: "Prepare your PC"
lang: en
translation_key: before-you-start
description: "Save a working configuration and measure performance before tuning."
permalink: /docs/start/prepare/
last_checked: 2026-11-03
applicable_to: Windows 11, Windows 10 (legacy), NVIDIA, AMD, Intel GPU and CPU
redirect_from:
  - /docs/01-before-you-start.html
---

## 1. Save a working configuration

Before changing Windows, BIOS or driver settings, back up important documents and game saves. Check whether cloud saves are enabled for the games you use; do not assume every game synchronizes its saves.

Record your current graphics settings, driver version, monitor refresh rate and any custom BIOS settings. Screenshots are enough for most settings. Keep the screenshots outside the folder you intend to modify.

If System Protection is available, search Windows for **Create a restore point**, select the system drive, and create a named restore point. It is not a personal-file backup and does not restore BIOS settings. If device encryption or BitLocker is active, make sure your recovery key is available to you before firmware changes. Never publish that key.

## 2. Check basic health

Open **Ctrl + Shift + Esc → Performance** and confirm the installed RAM, GPU and drives are recognized. Check available disk space in Settings → System → Storage. Test the PC at known stable settings if crashes have already appeared.

During a familiar game, check CPU/GPU temperatures and clocks. Look for an unexpected drop in performance after warming up. Do not start a stress test if the PC is shutting down unexpectedly or cooling is obviously failing.

## 3. Establish a baseline

Use the same scene, game version, graphics settings, resolution, sync mode and capture tool. Warm up before measuring so loading or initial shader compilation does not dominate the result. Capture at least three comparable runs, and retain the original data.

| Record | Your result |
| --- | --- |
| Game, map and graphics preset | |
| Resolution, refresh rate and FPS cap | |
| GPU driver and sync mode | |
| Average FPS and 1% lows | |
| Frame-time spikes | |
| CPU/GPU temperatures and GPU load | |

Use the same method for calculating 1% lows across comparisons. Do not mix values from different tools as though they are identical.

## 4. Change one thing and repeat

For example, compare the current game graphics settings with one lower-cost effect. Keep other settings the same and repeat the same runs. If an improvement is inconsistent, collect more data instead of treating it as confirmed. Restore the original setting if it makes the game worse.

Write down how to undo each change. A stable PC does not need every optimization in this guide.

Optional: [benchmark worksheet]({{ '/docs/benchmarks/benchmark-templates/' | relative_url }}) · [Microsoft System Protection](https://support.microsoft.com/en-us/windows/experience/backup-recovery/system-protection)
