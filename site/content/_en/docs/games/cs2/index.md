---
nav_order: 101
layout: doc
title: "Counter-Strike 2"
description: "Counter-Strike 2 settings, latency, FPS caps, configuration, and testing guidance."
lang: en
translation_key: game-cs2
permalink: /docs/games/cs2/
redirect_from:
  - /docs/games/cs2.html
---

## Video settings

| Setting | Competitive starting point |
| --- | --- |
| Display mode | Fullscreen; compare borderless |
| Resolution / aspect ratio | Native or preferred competitive resolution |
| Refresh rate | Highest stable supported |
| V-Sync | Off for latency-first play |
| NVIDIA Reflex | Enabled; compare Boost if available |
| MSAA | Compare 2x and 4x with your FPS target |
| Shadows | Keep useful player-shadow visibility; lower other costly effects |
| Ambient occlusion, particles, shaders | Lower if GPU-limited |
| FSR | Off at native rendering; test only if GPU-limited |

Do not copy a professional player's resolution, sensitivity or FPS cap blindly. Use the same map and scene to compare frame times.

## Stutters and network

Enable in-game telemetry for frame time, ping and packet loss where available. Verify game files through Steam if problems begin after an update. Avoid legacy CS:GO launch options and unsupported console variables.

<a id="trust-factor"></a>

[Trust Factor]({{ '/docs/games/cs2/trust-factor/' | relative_url }}) · [Optional config example]({{ '/docs/games/cs2/config/' | relative_url }})

[Steam — Trusted Mode](https://help.steampowered.com/en/faqs/view/09a0-4879-4353-ef95)
