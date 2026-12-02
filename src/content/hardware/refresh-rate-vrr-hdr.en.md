---
layout: doc
title: "Display"
description: "Refresh rate, VRR, HDR and stable display settings."
lang: en
translation_key: display-basics
permalink: /docs/display/refresh-rate-vrr-hdr/
redirect_from:
  - /docs/display-basics.html
---

## What do Hz and FPS mean?

Hz tells you how often the monitor refreshes. FPS tells you how many frames the game produces each second. At 60 Hz, the interval between refreshes is about 16.7 ms; at 144 Hz it is about 6.9 ms. These are refresh intervals, not a measurement of total input latency.

## If Windows only shows 60 Hz

Check that you selected the correct monitor. Check the monitor's input settings, the cable and the capabilities of the GPU port. Some monitors require DisplayPort or a particular HDMI mode for their highest refresh rate. Consult the monitor manual rather than forcing a custom refresh rate.

If the screen goes black or flickers at a higher rate, return to a stable mode.

## Monitor menu

Start with the normal or balanced response-time/overdrive option. The fastest setting is not always clearest: it may create bright or dark trails behind moving objects. Compare the options while moving in a game. Keep HDR disabled for SDR content if the image looks better without it.

## Monitor setup

1. Connect the display using a port and cable that support the desired mode.
2. In Windows → System → Display → Advanced display, choose the correct monitor and highest stable supported refresh rate.
3. In the monitor menu, select a balanced overdrive mode; excessive overdrive can cause inverse ghosting.
4. Enable Adaptive-Sync in the monitor and driver if supported and desired.

| Goal | Setting to compare |
| --- | --- |
| Tear-free gaming | VRR + appropriate V-Sync and FPS cap |
| Lowest competitive latency | V-Sync off, measure tearing and responsiveness |
| HDR | Enable only with suitable display and content; calibrate |
| Black screens or flicker | Restore stable refresh rate, cable and VRR settings |

Do not assume overclocked refresh rates are better. Compare motion clarity and stability.

[Microsoft refresh rate](https://support.microsoft.com/en-us/windows/hardware/display-graphics/change-the-refresh-rate-on-your-monitor-in-windows)
