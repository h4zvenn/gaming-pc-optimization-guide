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

This guide is a starting checklist, not a measured ranking of monitors. Record the original settings and change one variable at a time.

## Refresh rate

In Windows 11, open Settings → System → Display → Advanced display. Select the correct monitor and an advertised refresh rate that works reliably at your intended resolution.

- Confirm the active rate in Windows and the monitor OSD.
- If a higher or overclocked mode produces blank screens, artifacts or stutter, return to the last stable mode.
- Check the monitor manual, cable and GPU output capabilities before changing resolution or refresh rate.

Windows Dynamic Refresh Rate (DRR) can change refresh rate according to activity. If it limits refresh rate in a game, compare with DRR disabled. DRR and game-oriented variable refresh rate are not interchangeable settings.

## Variable refresh rate

Check support in the monitor manual and GPU driver. Compare VRR on and off using the same game and frame limiter. V-Sync and frame-cap behavior depends on the game, driver and display; do not assume one global setting works everywhere.

## HDR

Test HDR only with a compatible display and game. Compare SDR and HDR for visibility and comfort; HDR is not an FPS optimization. Restore the original Windows and game settings if the result is worse.

## Verification and rollback

Record resolution, refresh rate, VRR, V-Sync, frame cap and HDR. Compare frame times and visible artifacts in a repeatable scene. Restore the original values and restart the game if necessary.

## References

- [Microsoft: change display refresh rate](https://support.microsoft.com/en-gb/windows/hardware/display-graphics/change-the-refresh-rate-on-your-monitor-in-windows)
- [Microsoft: HDR settings](https://support.microsoft.com/en-gb/windows/hardware/display-graphics/hdr-settings-in-windows)

The Microsoft instructions support the Windows settings guidance. No monitor-specific latency or FPS results have been measured.
