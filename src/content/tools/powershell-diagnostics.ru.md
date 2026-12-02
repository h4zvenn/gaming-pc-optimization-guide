---
nav_order: 11
layout: doc
title: "PowerShell: оптимизация и диагностика ПК"
description: "Команды PowerShell для проверки нагрузки, управления знакомыми приложениями, диагностики и восстановления Windows."
lang: ru
translation_key: powershell-diagnostics
permalink: /ru/docs/utilities/powershell-diagnostics/
redirect_from:
  - /ru/docs/09-powershell-diagnostics.html
---

Начни с PowerShell без прав администратора. Команды проверки только читают данные. Действия, изменяющие систему, отмечены отдельно: выполняй их только при необходимости.

## Готовое меню

[GamingPCGuide-Diagnostics.bat](/downloads/tools/GamingPCGuide-Diagnostics.bat) · [GamingPCGuide-Diagnostics.ps1](/downloads/tools/GamingPCGuide-Diagnostics.ps1)

Скачай оба файла в одну папку, проверь исходный код и запусти BAT. Отчёт сохраняется локально после подтверждения. Он может содержать имена устройств, пути и сетевые сведения: проверь перед отправкой. Не обходи политику выполнения.

## Проверь фоновую нагрузку перед оптимизацией

Начни с проверок без изменения системы. Ниже — доступная физическая память Windows и объём памяти процессов, а не показатели FPS.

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

Текущую нагрузку CPU, GPU и диска проверь в диспетчере задач. Сохрани работу и закрой лишние приложения через их меню. Браузер, ресурсоёмкое приложение, загрузка или сборка могут создавать реальную нагрузку, но большой объём занятой RAM сам по себе не доказывает проблему.

## Заверши конкретное приложение только при необходимости

Если знакомая программа зависла, определи точный PID в списке выше. Сначала сохрани работу. Не выбирай системные службы, античит, драйверы и программы, обеспечивающие удалённое подключение.

```powershell
$targetPid = [int](Read-Host 'Enter the verified process ID')
Get-Process -Id $targetPid -ErrorAction Stop |
    Select-Object Name, Id, Path
Stop-Process -Id $targetPid -WhatIf
```

Последняя команда показывает предполагаемое завершение процесса без изменений. Только после повторной проверки процесса и с учётом возможной потери несохранённой работы выполни в том же терминале:

```powershell
Stop-Process -Id $targetPid -Confirm
```

Не используй массовое завершение по списку имён и не останавливай неизвестные процессы. При необходимости снова открой приложение. Сравни одну и ту же игровую сцену до и после: освобождение RAM не доказывает прирост FPS.

## Проверь место на диске и автозагрузку

```powershell
Get-PSDrive -PSProvider FileSystem |
    Select-Object Name,
        @{Name='FreeGB';Expression={[math]::Round($_.Free / 1GB, 2)}}
Get-CimInstance Win32_StartupCommand |
    Select-Object Name, Location
powercfg /list
```

В параметрах Windows или диспетчере задач отключай только знакомые ненужные записи автозагрузки; для отмены включи ту же запись. Временные файлы проверяй через параметры памяти Windows, а не массовым удалением папок. Оставь файл подкачки под управлением системы и не отключай защиту.

Для подробной проверки используй [каталог программ](/ru/docs/utilities/system-utilities/) и [GitHub-проекты для настройки Windows](/ru/docs/utilities/optimization-tools/). Не запускай непроверенные скрипты из интернета.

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
