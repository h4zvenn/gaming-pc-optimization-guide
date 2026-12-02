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

## Check the result

Launch a game you know well and compare the same scene. If FPS is fine but the picture jerks, look at [frame times and stutter]({{ '/docs/troubleshooting/diagnose/' | relative_url }}). Do not disable Defender, Windows Update or the page file for gaming.

Menu names may differ with your Windows version and language.

Sources: [Microsoft — windowed games](https://support.microsoft.com/en-au/windows/hardware/display-graphics/optimizations-for-windowed-games-in-windows-11), [Microsoft — display refresh rate](https://support.microsoft.com/en-us/windows/hardware/display-graphics/change-the-refresh-rate-on-your-monitor-in-windows).
