---
nav_order: 202
layout: doc
title: "Intel Core and Arc"
description: "Review Intel CPU memory profiles, power limits, Arc drivers, XeSS, and Resizable BAR using model-specific guidance."
lang: en
translation_key: hardware-intel
permalink: /docs/hardware/intel/
redirect_from:
  - /docs/hardware/intel.html
  - /docs/hardware/intel-cpu.html
  - /docs/hardware/intel-gpu.html
---

## CPU

Use the motherboard's supported Intel default power and current limits. Install supported firmware and chipset drivers. Enable an XMP profile only after checking memory compatibility; test stability before adjusting voltage or power.

## GPU

For Intel Arc, verify Resizable BAR support and enable it using the board manual. Install the supported graphics driver for the exact GPU. On laptops, start with OEM drivers if generic drivers cause problems.

Use the game's native graphics options. Test XeSS Quality first if GPU-limited. Enable compatible VRR only if the display supports it. Leave driver overrides at default until a specific issue is measured.

Do not apply unlimited CPU power, disable E-cores or force a PCIe generation as a universal gaming tweak.

[Intel support](https://www.intel.com/content/www/us/en/support.html) · [Processor specifications](https://ark.intel.com/)
