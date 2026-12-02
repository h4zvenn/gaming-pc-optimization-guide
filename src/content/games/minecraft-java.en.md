---
nav_order: 102
layout: doc
title: "Minecraft Java"
description: "Minecraft Java performance settings, JVM options, mods, and testing guidance."
lang: en
translation_key: game-minecraft-java
permalink: /docs/games/minecraft-java/
redirect_from:
  - /docs/games/minecraft-java.html
---

## Video settings

| Setting | Starting point |
| --- | --- |
| Render distance | 8–12 chunks; increase after testing |
| Simulation distance | 5–8 chunks where configurable |
| Graphics | Fast if GPU-limited |
| Clouds and particles | Reduce if costly |
| Shaders | Off for baseline |
| FPS cap | Sustainable value for your display and goal |

For modded installations, match the Java version and loader required by the pack. Use the launcher-managed runtime for vanilla. Allocate memory according to actual pack requirements; excessive heap allocation is not an FPS fix.

## Diagnose stutter

Test in the same world, route and conditions. Separate new chunk generation from already loaded terrain. On a multiplayer server, distinguish client FPS from server tick delays. Back up worlds before changing game versions or mods.

[Official Minecraft help](https://help.minecraft.net/)
