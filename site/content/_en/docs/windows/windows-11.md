---
nav_order: 7
layout: doc
title: "Windows 11 gaming settings"
description: "Review Windows 11 settings for gaming, display, background activity, and power; not every option applies to Windows 10."
lang: en
translation_key: windows-11
permalink: /docs/windows/windows-11/
redirect_from:
  - /docs/05-windows-11.html
---

## Quick setup checklist

Before tuning, run `winver` and note your Windows version. Install supported Windows updates, reboot if needed, and confirm the graphics and chipset drivers work. Do not start with registry packs or a clean Windows installation.

| Item | Where to check | Starting point |
| --- | --- | --- |
| Display resolution | System → Display | Native resolution |
| Refresh rate | System → Display → Advanced display | Highest stable rate, not necessarily an overclock |
| Game Mode | Gaming → Game Mode | On |
| Background capture | Gaming → Captures | Off if unused |
| Graphics preference | System → Display → Graphics | Intended GPU on multi-GPU systems |
| Power mode | System → Power & battery | Balanced as a desktop baseline |
| Page file | Advanced system settings → Performance → Advanced | System managed |

On a laptop, use AC power and compare the manufacturer's supported performance mode. If an optional monitor overclock causes freezes, return to its rated refresh rate before changing Windows.

## 1. Turn on Game Mode

Press **Win + I → Gaming → Game Mode** and turn it on. This helps Windows prioritize gaming. It is not a guaranteed FPS boost, but it is a sensible default.

## 2. Check your monitor

Open **Settings → System → Display → Advanced display**. Select your gaming monitor and choose its highest stable refresh rate. For example, if you own a 144 Hz monitor but Windows is set to 60 Hz, you are not getting the full benefit of that display.

## 3. Choose the correct graphics card

Open **Settings → System → Display → Graphics**. Select the game (add its executable if necessary), open its graphics options and choose **High performance** if your laptop or PC has multiple GPUs. Check that the listed GPU is the one you want. On a PC with only one GPU this may make no difference.

## 4. Windowed games and HAGS

In Graphics settings, find **Optimizations for windowed games**. Enable it for compatible DirectX 10/11 windowed or borderless games. If a particular game has issues, disable it for that game and compare.

Hardware-accelerated GPU scheduling (HAGS) is a separate setting. Leave it at its current value unless diagnosing a problem or a feature requires it. Restart Windows after changing it.

## 5. Turn off unused background recording

Open **Settings → Gaming → Captures**. Turn off background recording if you never save gameplay clips. This does not prevent you from recording manually when needed.

## 6. Check power and startup apps

Open **Settings → System → Power & battery**. Start with Balanced; on a laptop connected to its charger, compare the manufacturer's performance mode. Press **Ctrl + Shift + Esc**, open Startup apps and disable only recognizable applications you do not need when Windows starts.

## Troubleshoot one setting at a time

If a game uses the wrong GPU, add its actual executable to Graphics settings, select Options, verify the GPU name and relaunch the game. Compare exclusive fullscreen and borderless only when both are supported. Windowed game optimizations and HAGS are different features; do not toggle them together.

If a game stutters after an update, allow shader compilation to finish, check background downloads and compare the previous graphics settings. Do not routinely delete shader caches. In Settings → System → Storage, review temporary files before deletion, particularly the Downloads category.

Use Task Manager to investigate sustained CPU, GPU and disk activity. Close unnecessary applications normally after saving work. Low free RAM alone does not demonstrate a performance problem. Keep Defender, Windows Update, the firewall and system-managed virtual memory enabled. Menu names may vary with your Windows version.

## Verify and undo

Capture three comparable runs in the same scene. Record average FPS, 1% lows, frame times and temperatures. Change one option and repeat. Restore the original setting if the improvement is not reproducible. If crashes appear, run `perfmon /rel` and inspect the first failure.

Further reading: [frame times and stutter]({{ '/docs/troubleshooting/diagnose/' | relative_url }}).

Sources: [Microsoft — windowed games](https://support.microsoft.com/en-au/windows/hardware/display-graphics/optimizations-for-windowed-games-in-windows-11), [Microsoft — display refresh rate](https://support.microsoft.com/en-us/windows/hardware/display-graphics/change-the-refresh-rate-on-your-monitor-in-windows).

Official reference: [Microsoft — startup apps](https://support.microsoft.com/en-us/windows/experience/startup-boot/configure-startup-applications-in-windows).
