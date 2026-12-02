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
