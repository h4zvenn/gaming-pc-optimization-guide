---
nav_order: 11
layout: doc
title: "PowerShell diagnostics"
description: "Use safe PowerShell commands to inspect hardware, services, network status, and system errors."
lang: en
translation_key: powershell-diagnostics
permalink: /docs/utilities/powershell-diagnostics/
redirect_from:
  - /docs/09-powershell-diagnostics.html
---

Open PowerShell without administrator rights. The commands below inspect the system; they do not optimize it.

## Read-only menu

[GamingPCGuide-Diagnostics.bat]({{ '/downloads/tools/GamingPCGuide-Diagnostics.bat' | relative_url }}) · [GamingPCGuide-Diagnostics.ps1]({{ '/downloads/tools/GamingPCGuide-Diagnostics.ps1' | relative_url }})

Download both files to one folder, inspect the source and run the BAT. Reports are saved locally after confirmation. Review device names, paths and network information before sharing. Do not bypass execution policy.

## CPU / GPU / RAM

```powershell
Get-CimInstance Win32_Processor | Select-Object Name, NumberOfCores, NumberOfLogicalProcessors
Get-CimInstance Win32_VideoController | Select-Object Name, DriverVersion
Get-CimInstance Win32_PhysicalMemory | Select-Object Capacity, Speed, ConfiguredClockSpeed
```

## Storage and power

```powershell
Get-PhysicalDisk | Select-Object FriendlyName, MediaType, HealthStatus, Size
Get-PSDrive -PSProvider FileSystem
powercfg /getactivescheme
```

## Processes and services

```powershell
Get-Process | Sort-Object WorkingSet64 -Descending | Select-Object -First 10 Name, Id, WorkingSet64
Get-CimInstance Win32_StartupCommand | Select-Object Name, Command
Get-Service | Where-Object Status -eq 'Running'
```

Use Task Manager for live CPU utilization: the CPU property of Get-Process is cumulative processor time.

<a id="network"></a>

## Connectivity

```powershell
Get-NetIPConfiguration
Get-NetAdapter | Select-Object Name, Status, LinkSpeed
Test-Connection 1.1.1.1 -Count 10
```

This is a basic ICMP connectivity test, not the game server's latency.

## WHEA

```powershell
Get-WinEvent -FilterHashtable @{ LogName = 'System'; ProviderName = 'Microsoft-Windows-WHEA-Logger' } -MaxEvents 20 | Select-Object TimeCreated, Id, Message
```

No events does not prove stability. Restore stock settings if errors occur.

## Windows repair

Only for suspected Windows corruption, in an administrator terminal. These commands repair system files; they are not FPS tweaks.

```powershell
DISM /Online /Cleanup-Image /RestoreHealth
sfc /scannow
```

[Microsoft — DISM](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/repair-a-windows-image?view=windows-11)
