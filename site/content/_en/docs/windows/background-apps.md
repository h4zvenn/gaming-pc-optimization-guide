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

## Find what is slowing down your PC

While the problem is happening, press **Ctrl + Shift + Esc**. In Processes, click CPU, GPU, Memory or Disk to sort by usage. Look for a familiar app doing work you do not need during a match, such as a browser streaming video or a launcher downloading an update.

Open that app and pause its activity or close it normally. Do not end unfamiliar Windows processes. A high RAM percentage is not automatically a problem: check whether performance actually improves.

## Stop an app starting with Windows

In Task Manager, open Startup apps. Right-click a recognizable nonessential app and choose Disable. Restart Windows to check. You can enable it again in the same place.

## Find the source

Open Task Manager → Processes. Sort by CPU, GPU, memory or disk during the problem. Close unnecessary applications normally before ending tasks.

| Source | Action |
| --- | --- |
| Browser video or many tabs | Close unused tabs |
| Game launcher downloads | Pause until the match ends |
| Cloud sync | Pause large transfers temporarily |
| Recording / overlays | Disable one at a time and compare |
| RGB / peripheral tools | Close only if needed functions remain available |

## Startup

Task Manager → Startup apps: disable entries you recognize and do not need at sign-in. Keep hardware, security and accessibility components unless the vendor documents an alternative.

Do not terminate unknown system processes. If the problem persists with only the game running, check [the bottleneck]({{ '/docs/start/bottleneck/' | relative_url }}).

## Useful tools

Process Explorer and Autoruns can help when Task Manager does not show enough detail. [Instructions and downloads]({{ '/docs/utilities/system-utilities/' | relative_url }}).
