---
nav_order: 20
layout: doc
title: "Optimization Tools"
description: "Evaluate third-party optimization tools based on evidence, risks, and measurable results."
lang: en
translation_key: optimization-tools-evidence
permalink: /docs/utilities/optimization-tools/
redirect_from:
  - /docs/18-optimization-tools-evidence.html
---

> A third-party tool can publish a claim, documentation, and code. Independent testing confirms the actual effect. This guide requires all three layers before citing an FPS or latency number.

## How to read tool entries

| Layer | Question |
| --- | --- |
| Claimed by developer | What does the tool advertise? |
| Confirmed by docs or code | What does official documentation or source code show? |
| Confirmed by test | What did independent measurement show? |

---

## Current review status

This page does not currently document a reproducible, source-backed review of a named third-party optimization tool. It therefore endorses no booster, debloat utility, registry tweaker, or “FPS optimizer,” and makes no FPS-gain claim.

## What evidence a tool review needs

| Review area | Minimum evidence |
| --- | --- |
| Publisher and distribution | Identifiable publisher, official download, version, date, and license |
| Actions performed | Documentation or source code showing each service, registry, driver, security, or scheduled-task change |
| Performance claim | Repeatable before/after test on the same game, build, scene, settings, and measurement tool |
| Safety | Effects on Windows Update, Defender, Firewall, anti-cheat, drivers, backups, and restore options |
| Rollback | Documented way to restore every changed setting, including when the tool fails partway through |

If any action or rollback cannot be verified, do not run the tool on a gaming PC. Prefer built-in Windows settings and official vendor utilities for a specific task.

---

## Safer alternatives

- Diagnose the bottleneck with [Find the Bottleneck]({{ '/docs/start/bottleneck/' | relative_url }}).
- Change supported in-game, Windows, or driver settings directly and one at a time.
- Record results using [Benchmark Templates]({{ '/docs/benchmarks/benchmark-templates/' | relative_url }}).
- Never disable Defender, Firewall, Windows Update, or anti-cheat protections for a performance claim.

---

## Next step

[AI, Software & Disk Cleanup]({{ '/docs/windows/disk-cleanup/' | relative_url }})
