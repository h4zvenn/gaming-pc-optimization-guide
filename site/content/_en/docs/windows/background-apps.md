---
nav_order: 9
layout: doc
title: "Background applications"
description: "Find heavy background apps, review startup entries, reduce overlays and downloads, and avoid unsafe process termination."
lang: en
translation_key: background-apps
permalink: /docs/windows/background-apps/
redirect_from:
  - /docs/07-background-apps.html
---

## Identify the application causing load

Open **Ctrl + Shift + Esc → Processes** during the problem. Sort by CPU, GPU and Disk in turn. Memory usage helps identify pressure, but a large working set alone does not prove that an app is hurting FPS. Inspect the Performance tab for total memory and disk activity.

Save work and close unnecessary apps through their own menus. Use End task only for a recognized unresponsive app if you can afford to lose its unsaved work.

| Workload | Action before gaming |
| --- | --- |
| Browser | Close unused tabs, streaming video and downloads |
| Launcher | Pause updates; keep the launcher if the game requires it |
| Cloud synchronization | Pause large transfers temporarily |
| Recording / overlays | Disable unused features one at a time |
| Local AI, builds and development servers | Save work and stop the specific workload |
| Voice chat and peripheral software | Keep required voice, sound and device-profile functions |

Do not terminate processes by a generic name such as python.exe or node.exe without identifying the owning application. The runtime may be running a remote-control tool or server you still need.

## Change startup behavior

1. Open Task Manager → Startup apps.
2. Select a recognizable application you do not need immediately after sign-in.
3. Disable its startup entry and restart Windows when convenient.
4. Verify that devices and applications work. Enable the entry again if needed.

This does not uninstall the application or necessarily close an existing session. Some apps also have their own start-with-Windows option.

## Keep the PC functional

Do not end the Windows desktop, unknown service hosts, networking, audio or graphics drivers, anti-cheat or security software. Do not mass-disable services. Check the executable location and publisher if you cannot identify a process. For more detail, Process Explorer and Autoruns are listed in the [tool catalog]({{ '/docs/utilities/system-utilities/' | relative_url }}).

## Verify

Repeat the same game scene with and without the selected workload. Compare frame times and CPU/GPU usage. If only free memory changes but gameplay does not, no performance improvement has been demonstrated.

Source: [Microsoft — startup applications](https://support.microsoft.com/en-us/windows/experience/startup-boot/configure-startup-applications-in-windows).
