---
nav_order: 25
layout: doc
title: "Overclocking and undervolting"
description: "A cautious, optional approach to memory profiles, GPU tuning, and power limits with stability testing and rollback."
lang: en
translation_key: overclocking-and-undervolting
permalink: /docs/hardware/overclock-undervolt/
redirect_from:
  - /docs/23-overclocking-and-undervolting.html
---

## When tuning is worth testing

First establish stock stability and a repeatable baseline. Overclocking can raise power and temperature; undervolting can reduce power but also cause errors or clock stretching.

| Change | What to check |
| --- | --- |
| XMP / EXPO | Memory errors, boot stability |
| CPU boost / curve | Effective clocks, WHEA, light-load and game stability |
| GPU voltage / frequency | Artifacts, crashes, sustained clocks |
| Fan curve | Temperatures and noise |

Use only supported controls. Save a working profile, change one setting at a time and test it. Do not copy voltage values from a different chip. Check warranty terms before changing settings outside specifications.

If a test fails, restore the previous working setting. Do not increase voltage to compensate without model-specific expertise.

[Stability tests]({{ '/docs/hardware/temperatures/' | relative_url }})
