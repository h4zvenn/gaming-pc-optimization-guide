---
nav_order: 21
layout: doc
title: "Free up disk space"
description: "Remove unused AI tools and reclaim disk space without breaking required applications."
lang: en
translation_key: ai-software-and-disk-cleanup
permalink: /docs/windows/disk-cleanup/
redirect_from:
  - /docs/19-ai-software-and-disk-cleanup.html
---

## Safe cleanup

Open Settings → System → Storage. Review Temporary files and Cleanup recommendations. Confirm the contents before deletion, especially Downloads and previous Windows installations.

- Uninstall unused apps and games through Settings or their launchers.
- Move personal archives to another drive after backing them up.
- Use the application's own cleanup tools for caches and downloaded AI models.
- Keep enough room for updates, shader caches and the page file.

Do not delete WinSxS, System32, Windows Installer, DriverStore or unknown AppData directories by hand. Do not purge shader caches as a routine FPS tweak: rebuilding them can cause stutter.

Check available space again. If loading is still slow, inspect drive health using the SSD vendor's tool.
