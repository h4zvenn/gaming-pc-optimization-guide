---
nav_order: 13
layout: doc
title: "Tweaks to avoid"
description: "Avoid risky debloat scripts, registry hacks, RAM cleaners, and blanket service disabling."
lang: en
translation_key: what-not-to-do
permalink: /docs/troubleshooting/mistakes/
redirect_from:
  - /docs/11-what-not-to-do.html
---

| Advice | Why to avoid it |
| --- | --- |
| Modified Windows images and unknown debloat scripts | Unclear changes, security and update risks |
| Disable Defender, firewall, UAC, Windows Update | Loss of security, possible game and system failures |
| Disable dozens of services | Can break networking, audio and installation |
| RAM cleaners / disable page file | May increase paging or cause allocation failures |
| HPET, timer, BCD and scheduler packs | No universal gain; can cause regressions |
| Registry FPS packs | Often obsolete or unrelated to the measured problem |
| Copy CPU/GPU voltage and memory timings | Stability varies by component |
| Anti-cheat bypasses or input automation | Account and compatibility risks |

Use supported settings and diagnose the actual limit. Review scripts before execution, keep a backup and test one change at a time.

[Prepare your PC]({{ '/docs/start/prepare/' | relative_url }})
