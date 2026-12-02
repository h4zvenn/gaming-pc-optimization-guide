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

## Practical firmware setup and recovery

Press **Win + R → msinfo32** to identify the motherboard model, BIOS version and boot mode. Check the exact motherboard revision against its manual. To enter UEFI, save your work, restart and press the manufacturer's setup key (often Delete or F2). On supported PCs, Windows advanced startup also offers UEFI Firmware Settings.

Before enabling a memory profile, verify module placement and kit compatibility. Record the original memory settings, select one supported profile and reboot. Check its reported transfer rate in Windows. DDR rates are measured in MT/s; older utilities may label them MHz. XMP and EXPO run memory outside standard settings and may affect warranty coverage.

Memory training can make the first boot longer than normal. Follow the board manual rather than repeatedly interrupting startup. If errors or boot failures appear, revert the profile; if necessary, use the board-specific CMOS recovery procedure. Never copy another user's memory or SoC voltage.

## Resizable BAR and boot compatibility

Resizable BAR may require UEFI boot, Above 4G Decoding and compatible firmware. Do not disable CSM on a legacy Windows installation without verifying boot compatibility. After configuring a supported system, check BAR status in your graphics software or GPU-Z. Not every game benefits.

## Check hardware

Install memory in the slots specified by the motherboard manual. Connect the display to the intended GPU, check cooling and GPU power connections.

## Stability test

After a firmware change, check memory speed, temperatures and clocks. Run an appropriate memory test and inspect Event Viewer → Windows Logs → System for WHEA errors. A successful boot or one benchmark does not prove stability. Restore known stable settings if new errors appear.

When updating firmware, use the vendor's exact-model instructions and reliable power. Review release notes and record settings first; updates can reset them. Do not interrupt the update. Check default stability before restoring an old profile.

[Temperature and stability checks]({{ '/docs/hardware/temperatures/' | relative_url }})

Official reference: [AMD — EXPO technology and limitations](https://www.amd.com/en/products/processors/technologies/expo.html).
