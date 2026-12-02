---
nav_order: 11
layout: doc
title: "Диагностика PowerShell"
description: "Безопасная проверка компонентов, драйверов, служб, сети и ошибок Windows."
lang: ru
translation_key: powershell-diagnostics
permalink: /ru/docs/utilities/powershell-diagnostics/
redirect_from:
  - /ru/docs/09-powershell-diagnostics.html
---

Открой PowerShell без прав администратора. Команды ниже читают состояние системы, а не оптимизируют её.

## Готовое меню

[GamingPCGuide-Diagnostics.bat]({{ '/downloads/tools/GamingPCGuide-Diagnostics.bat' | relative_url }}) · [GamingPCGuide-Diagnostics.ps1]({{ '/downloads/tools/GamingPCGuide-Diagnostics.ps1' | relative_url }})

Скачай оба файла в одну папку, проверь исходный код и запусти BAT. Отчёт сохраняется локально после подтверждения. Он может содержать имена устройств, пути и сетевые сведения: проверь перед отправкой. Не обходи политику выполнения.

## CPU / GPU / RAM

```powershell
Get-CimInstance Win32_Processor | Select-Object Name, NumberOfCores, NumberOfLogicalProcessors
Get-CimInstance Win32_VideoController | Select-Object Name, DriverVersion
Get-CimInstance Win32_PhysicalMemory | Select-Object Capacity, Speed, ConfiguredClockSpeed
```

## Накопители и питание

```powershell
Get-PhysicalDisk | Select-Object FriendlyName, MediaType, HealthStatus, Size
Get-PSDrive -PSProvider FileSystem
powercfg /getactivescheme
```

## Процессы и службы

```powershell
Get-Process | Sort-Object WorkingSet64 -Descending | Select-Object -First 10 Name, Id, WorkingSet64
Get-CimInstance Win32_StartupCommand | Select-Object Name, Command
Get-Service | Where-Object Status -eq 'Running'
```

Текущую загрузку CPU смотри в диспетчере задач: свойство CPU у Get-Process показывает накопленное процессорное время.

<a id="network"></a>

## Сеть

```powershell
Get-NetIPConfiguration
Get-NetAdapter | Select-Object Name, Status, LinkSpeed
Test-Connection 1.1.1.1 -Count 10
```

Это базовая проверка ICMP, а не пинг игрового сервера.

## WHEA

```powershell
Get-WinEvent -FilterHashtable @{ LogName = 'System'; ProviderName = 'Microsoft-Windows-WHEA-Logger' } -MaxEvents 20 | Select-Object TimeCreated, Id, Message
```

Отсутствие событий не доказывает стабильность. При ошибках верни штатные параметры.

## Восстановление Windows

Только при подозрении на повреждение Windows, в терминале администратора. Эти команды изменяют системные файлы и не являются FPS-твиками.

```powershell
DISM /Online /Cleanup-Image /RestoreHealth
sfc /scannow
```

[Microsoft — DISM](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/repair-a-windows-image?view=windows-11)
