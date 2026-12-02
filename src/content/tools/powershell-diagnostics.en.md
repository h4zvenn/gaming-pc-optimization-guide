---
nav_order: 11
layout: doc
title: "PowerShell: PC optimization and diagnostics"
description: "Practical PowerShell commands for checking PC load, managing known applications, diagnosing Windows and repairing system files."
lang: en
translation_key: powershell-diagnostics
permalink: /docs/utilities/powershell-diagnostics/
redirect_from:
  - /docs/09-powershell-diagnostics.html
---

Start with PowerShell without administrator rights. The read-only commands inspect the system. Actions that make changes are marked separately and should only be used when necessary.

## Read-only menu

[GamingPCGuide-Diagnostics.bat](/downloads/tools/GamingPCGuide-Diagnostics.bat) · [GamingPCGuide-Diagnostics.ps1](/downloads/tools/GamingPCGuide-Diagnostics.ps1)

Download both files to one folder, inspect the source and run the BAT. Reports are saved locally after confirmation. Review device names, paths and network information before sharing. Do not bypass execution policy.

## Check background load before optimizing

Start with read-only checks. The values below show physical memory available to Windows and process working sets; they are not FPS scores.

```powershell
$os = Get-CimInstance Win32_OperatingSystem
[pscustomobject]@{
    TotalRAMGB = [math]::Round($os.TotalVisibleMemorySize / 1MB, 2)
    FreeRAMGB  = [math]::Round($os.FreePhysicalMemory / 1MB, 2)
}
Get-Process |
    Sort-Object WorkingSet64 -Descending |
    Select-Object -First 10 Name, Id,
        @{Name='RAM_MB';Expression={[math]::Round($_.WorkingSet64 / 1MB)}}
```

Check live CPU, GPU and disk usage in Task Manager. Save your work and close unnecessary apps from their own menus. A browser, resource-intensive application, download or build may cause real background load; a large RAM number alone does not demonstrate a performance problem.

## Close a specific application only when necessary

For a known, unresponsive app, identify its exact process ID in the list above. Save work first. Do not select system services, anti-cheat, driver processes or an application that provides your remote connection.

```powershell
$targetPid = [int](Read-Host 'Enter the verified process ID')
Get-Process -Id $targetPid -ErrorAction Stop |
    Select-Object Name, Id, Path
Stop-Process -Id $targetPid -WhatIf
```

The last line previews termination without making a change. Only after verifying the process again, and accepting that unsaved work may be lost, run the following in the same terminal:

```powershell
Stop-Process -Id $targetPid -Confirm
```

Do not use a blanket list of process names or stop unknown processes. Reopen the application if you still need it. Compare the same game scene before and after; freeing RAM is not proof of higher FPS.

## Check disk space and startup

```powershell
Get-PSDrive -PSProvider FileSystem |
    Select-Object Name,
        @{Name='FreeGB';Expression={[math]::Round($_.Free / 1GB, 2)}}
Get-CimInstance Win32_StartupCommand |
    Select-Object Name, Location
powercfg /list
```

Use Windows Settings or Task Manager to disable only the startup entries you recognize, and enable the same entry to undo the change. Review temporary files using Windows Storage settings rather than deleting directories recursively. Keep the page file managed by Windows and security services enabled.

For deeper inspection, use the [software catalog](/docs/utilities/system-utilities/) and [GitHub configuration projects](/docs/utilities/optimization-tools/). Do not execute unreviewed scripts from the internet.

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
