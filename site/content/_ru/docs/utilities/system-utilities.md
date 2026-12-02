---
nav_order: 30
translation_key: system-tools
title: "Инструменты диагностики"
layout: doc
lang: ru
description: "Диагностика памяти, процессов, температур, времени кадра и задержек драйверов."
permalink: /ru/docs/utilities/system-utilities/
redirect_from:
  - /ru/docs/tools/
---

| Инструмент | Для чего |
| --- | --- |
| Диспетчер задач | Текущая нагрузка CPU, GPU, памяти и диска |
| [HWiNFO](https://www.hwinfo.com/) | Температуры, частоты и лимиты |
| [PresentMon](https://github.com/GameTechDev/PresentMon) | Время кадра и GPU Busy |
| [CapFrameX](https://www.capframex.com/) | Повторяемые замеры времени кадра |
| [RAMMap](https://learn.microsoft.com/en-us/sysinternals/downloads/rammap) | Категории использования памяти |
| [Process Explorer](https://learn.microsoft.com/en-us/sysinternals/downloads/process-explorer) | Подробности процессов |
| [LatencyMon](https://www.resplendence.com/latencymon) | Диагностика задержек драйверов и звука |

Сравнивай результаты одним инструментом. Standby RAM — повторно используемый кэш, а не обязательно проблема. LatencyMon измеряет поведение драйверов и планирования, а не задержку от мыши до экрана. Не очищай память и кэш регулярно ради FPS.

[Диагностика PowerShell]({{ '/ru/docs/utilities/powershell-diagnostics/' | relative_url }})
