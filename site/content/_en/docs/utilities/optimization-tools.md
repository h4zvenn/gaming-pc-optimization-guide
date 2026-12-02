---
nav_order: 20
layout: doc
title: "Windows optimizers and GitHub projects"
description: "What Windows configuration projects do and how to assess changes safely."
lang: en
translation_key: optimization-tools-evidence
permalink: /docs/utilities/optimization-tools/
redirect_from:
  - /docs/18-optimization-tools-evidence.html
---

Public source code makes changes inspectable, but does not guarantee safety or FPS gains. The projects below are described for evaluation, not endorsed as tested gaming presets.

## GitHub projects

### WinUtil

Installs apps and adjusts Windows preferences and maintenance settings.

Review the release and its source/configuration. Choose only the specific action you need; do not run an unreviewed download-and-execute command or apply an entire preset. Record the original setting and check how to undo it.

[Repository and documentation](https://github.com/ChrisTitusTech/winutil)

### Sophia Script

Configurable PowerShell module for Windows settings.

Choose a release compatible with your Windows and PowerShell version. Review each enabled function in its configuration. Do not copy presets for a different build.

[Repository and documentation](https://github.com/farag2/Sophia-Script-for-Windows)

### Win11Debloat

Removes selected apps and adjusts Windows preferences.

Read the current app list and reverting instructions. Select only recognized unused apps. Keep Microsoft Store, gaming services and security components you depend on. Reinstalling apps does not necessarily restore every setting.

[Repository and documentation](https://github.com/Raphire/Win11Debloat)

## Before making changes

1. Back up important files and create a restore point if available. A restore point is not a file backup.
2. Check Windows build compatibility and the action list.
3. Check how to undo each change. Skip it if rollback is unclear.
4. Do not disable security, updates, anti-cheat or the page file for FPS.
5. Change one setting and compare the same game scene.

## What most players should choose

For startup apps, start with Task Manager. For removing software, use Settings → Apps → Installed apps. For low FPS, start with the game's settings. Use third-party tools when built-in methods are insufficient.

[Tool library]({{ '/docs/utilities/system-utilities/' | relative_url }}) · [Windows settings]({{ '/docs/windows/windows-11/' | relative_url }})
