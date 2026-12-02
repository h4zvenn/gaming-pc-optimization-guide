---
nav_order: 5
layout: doc
title: "BIOS and memory"
description: "Review BIOS and hardware settings that affect gaming performance, stability, and memory configuration."
lang: en
translation_key: bios-and-hardware
permalink: /docs/hardware/bios-memory/
redirect_from:
  - /docs/03-bios-and-hardware.html
---

## Do you need to change BIOS?

If your PC is stable and you are happy with FPS, you can leave BIOS alone. Start by checking your RAM speed in **Task Manager → Performance → Memory**. Compare it with the specifications of your installed memory kit and motherboard; DDR memory transfer rates may be displayed in MT/s or labelled MHz.

To enter BIOS, save your work and restart the computer. Press the key documented for your motherboard (often Delete or F2). Menu layouts differ by model. If you cannot find an option, do not change unrelated settings.

## Memory profiles: XMP and EXPO

Look for XMP or EXPO in the memory or overclocking menu. If your hardware supports the profile, enable one profile, save and restart according to the motherboard manual. The first boot may take longer while the system trains memory. If the computer becomes unstable, restore the previous memory settings. These profiles run memory beyond standard settings and are not guaranteed on every system.

Avoid changing voltage, power limits or Curve Optimizer just because another player uses those settings.

## Before entering UEFI

Save important files and the BitLocker recovery key, if applicable. Record existing firmware settings. Use the manual for the exact motherboard model and revision.

| Option | Starting point |
| --- | --- |
| CPU boost, voltage and power limits | Manufacturer defaults |
| XMP / EXPO | Optional; enable the supported profile only after checking memory compatibility |
| Above 4G Decoding / Resizable BAR | Enable if supported by CPU, board, GPU and boot configuration |
| PCIe link speed | Auto |
| Secure Boot / TPM | Keep supported security defaults |
| C-states, SMT and virtualization | Leave at default unless diagnosing a documented issue |

## Check hardware

Install memory in the slots specified by the motherboard manual. Connect the display to the intended GPU, check cooling and GPU power connections.

Update BIOS only using the vendor's exact-model instructions and reliable power. Do not interrupt the update. If memory tuning fails, restore the previous settings or follow the manual's CMOS recovery procedure.

## Verify

Check memory speed, GPU link and Resizable BAR status. Test memory and real games; check WHEA events. XMP and EXPO are overclocking profiles, not guaranteed stable settings. Revert unstable changes before experimenting with PBO or undervolting.

[Temperature and stability checks]({{ '/docs/hardware/temperatures/' | relative_url }})
