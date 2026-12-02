---
nav_order: 30
translation_key: system-tools
title: Системные утилиты
layout: doc
lang: ru
description: "Диагностика памяти, процессов, температур, времени кадра и задержек драйверов."
permalink: /ru/docs/utilities/system-utilities/
redirect_from:
  - /ru/docs/tools/
---

Утилиты помогают измерять состояние ПК, но сами по себе не увеличивают FPS. Сравнивай результаты по [шаблону замеров]({{ '/ru/docs/benchmarks/benchmark-templates/' | relative_url }}).

> Скачивай программы из официальных источников. Не устанавливай неизвестные сборки и «ускорители RAM».

## Что использовать

| Утилита | Назначение | Источник |
| --- | --- | --- |
| RAMMap | Распределение физической памяти | [Microsoft Sysinternals](https://learn.microsoft.com/en-us/sysinternals/downloads/rammap) |
| Process Explorer | Потребление ресурсов процессами | [Microsoft Sysinternals](https://learn.microsoft.com/en-us/sysinternals/downloads/process-explorer) |
| Mem Reduct | Мониторинг памяти; очистка только как эксперимент | [Mem Reduct](https://www.memreduct.com/) |
| Resource Monitor | Диск, сеть, процессор, память | Встроенная команда `resmon` |
| HWiNFO | Температуры, частоты и мощность | [HWiNFO](https://www.hwinfo.com/) |
| LatencyMon | Диагностика задержек DPC/ISR | [LatencyMon](https://www.resplendence.com/latencymon) |
| CapFrameX, PresentMon | Измерение FPS и времени кадра | [CapFrameX](https://www.capframex.com/), [PresentMon](https://github.com/GameTechDev/PresentMon) |

## RAMMap

1. Запусти RAMMap от имени администратора.
2. На вкладке **Use Counts** изучи категории Active, Standby, Modified и Free.
3. На вкладке **Processes** проверь распределение памяти по процессам.
4. На вкладке **File Summary** изучи файловый кэш.

Малый объём Free сам по себе не означает проблему: Windows использует Standby как кэш. Если память почти исчерпана, игра подтормаживает при загрузке сцен или один процесс потребляет необычно много RAM, сначала устрани причину.

Меню **Empty** — диагностический инструмент, а не обязательная оптимизация. Очистка кэша может вызвать повторное чтение с диска и рывки.

## Mem Reduct

Начни с мониторинга. Оставь автоматическую очистку выключенной. Не запускай несколько очистителей одновременно.

Проверяй очистку только при воспроизводимой проблеме с памятью:

1. Запиши три одинаковых прогона без очистки, включая средний FPS, 1% low и время кадра.
2. Проведи один контролируемый эксперимент.
3. Повтори три прогона в тех же условиях.
4. Если устойчивого улучшения нет, не используй очистку.

## Другие инструменты

Для большинства задач достаточно Resource Monitor, Process Explorer и HWiNFO. Wireshark нужен для углублённого анализа сети, а не для уменьшения пинга.

См. [диагностику PowerShell]({{ '/ru/docs/utilities/powershell-diagnostics/' | relative_url }}).

[Английская версия]({{ '/docs/utilities/system-utilities/' | relative_url }}).
