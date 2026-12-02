---
layout: doc
lang: en
description: "A disabled-by-default CS2 configuration example with manual testing and rollback."
title: "CS2 configuration example"
translation_key: cs2-verified-configurations
parent_guide: game-cs2
permalink: /docs/games/cs2/config/
redirect_from:
  - /downloads/configs/cs2-verified-configurations.html
---

[Download cs2-autoexec.cfg]({{ '/downloads/configs/cs2-autoexec.cfg' | relative_url }}).

This is a manual configuration example, not a measured FPS preset. The setting lines are commented out by default.

## Use

1. Close CS2 and back up your existing configuration.
2. In Steam, browse installed files and put the example in `game/csgo/cfg/`.
3. Open it in a text editor. Uncomment only the setting you want to test; choose your value.
4. Enable the developer console, then in local practice enter `exec cs2-autoexec.cfg`.
5. Check for unsupported commands and compare the same scene.

## Undo

Restore the original values in the console or settings, comment the lines out and remove any automatic execution entry you added. Deleting the CFG alone does not undo applied settings.

[CS2 guide]({{ '/docs/games/cs2/' | relative_url }}) · [Steam Trusted Mode](https://help.steampowered.com/en/faqs/view/09a0-4879-4353-ef95)
