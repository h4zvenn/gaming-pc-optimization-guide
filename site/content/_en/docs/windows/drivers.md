---
nav_order: 6
layout: doc
title: "Drivers and updates"
description: "Manage chipset, GPU, and peripheral drivers safely without unnecessary clean installations."
lang: en
translation_key: drivers-and-updates
permalink: /docs/windows/drivers/
redirect_from:
  - /docs/04-drivers-and-updates.html
---

## Find out what hardware you have

Press **Ctrl + Shift + Esc → Performance** to see your processor and graphics card names. For the motherboard or laptop model, press **Win + R**, type `msinfo32` and press Enter. Look for System Model and BaseBoard Product.

Download drivers for that exact model and Windows version. If you have a laptop, start with the laptop manufacturer's support page, especially for chipset and hybrid graphics.

## How to install a graphics driver

Download the installer from your graphics card manufacturer's website. Close games, run the installer and follow its instructions. A short screen flicker during installation is normal. Restart if requested.

If a game starts crashing after an update, open **Device Manager → Display adapters → your GPU → Properties → Driver**. Try Roll Back Driver if available. Otherwise, install a known working compatible driver from the manufacturer.

## Install only what you need

1. Install supported Windows updates and restart.
2. Install chipset drivers from the platform vendor or laptop manufacturer.
3. Install the GPU driver for your exact model. Prefer the normal installer.
4. Install missing network, audio and peripheral drivers from the device manufacturer.

| Hardware | Official download |
| --- | --- |
| NVIDIA | [GeForce drivers](https://www.nvidia.com/en-us/geforce/drivers/) |
| AMD | [AMD drivers](https://www.amd.com/en/support/download/drivers.html) |
| Intel | [Intel support](https://www.intel.com/content/www/us/en/support.html) |

## If an update causes problems

Check Device Manager for errors. Record the old and new driver versions. Use the supported rollback option or reinstall a known working driver. Use a vendor cleanup tool only if ordinary installation or rollback fails. Expect shader rebuilding after some driver updates.

BIOS and SSD firmware are separate: read the exact model's release notes and backup instructions before updating. Avoid driver packs and automatic driver boosters.

## Useful tools

CPU-Z and GPU-Z help identify hardware; DDU is reserved for unresolved driver removal problems. [Instructions and downloads]({{ '/docs/utilities/system-utilities/' | relative_url }}).
