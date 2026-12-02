---
nav_order: 24
layout: doc
title: "Streaming and recording"
description: "Reduce the performance cost of recording and streaming by measuring encoder, capture, and overlay impact."
lang: en
translation_key: streaming-and-capture
permalink: /docs/knowledge-base/streaming-capture/
redirect_from:
  - /docs/22-streaming-and-capture.html
---

## Choose the capture method

Use a supported hardware encoder if available. Compare the same game with capture off and on. Hardware encoding still uses GPU resources and memory.

| Symptom | Check |
| --- | --- |
| Rendering lag | Reduce GPU load or capture resolution/FPS |
| Encoding lag | Choose a faster encoder preset or lower output settings |
| Network dropped frames | Reduce upload load or stream bitrate; check connection |
| Game stutter | Disable unnecessary overlays and compare capture modes |

Use a supported capture mode compatible with the game's anti-cheat. Do not assume one encoder preset or bitrate works everywhere. Record a short local sample before streaming.

[OBS troubleshooting](https://obsproject.com/kb/)
