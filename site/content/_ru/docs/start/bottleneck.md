---
nav_order: 4
layout: doc
title: "Найди ограничение производительности"
description: "Определи текущее ограничение производительности повторяемым тестом."
lang: ru
translation_key: find-the-bottleneck
permalink: /ru/docs/start/bottleneck/
redirect_from:
  - /ru/docs/02-find-the-bottleneck.html
---

## Тест на одной сцене

Запиши FPS, время кадра, загрузку GPU, температуры CPU/GPU и использование памяти. При необходимости ненадолго отключи лимит FPS и V-Sync, контролируя температуры. После теста верни оба параметра.

Уменьши разрешение рендера, не меняя другие настройки, и повтори тест.

| Результат | Следующий шаг |
| --- | --- |
| FPS вырос, GPU был сильно загружен | [Настройки графики]({{ '/ru/docs/graphics/gpu-settings/' | relative_url }}) |
| FPS почти не изменился | Проверь ограничения CPU, RAM, лимит кадров и фоновые процессы |
| Скачки времени кадра | Проверь RAM, VRAM, накопитель и компиляцию шейдеров |
| FPS падает при нагреве | [Охлаждение и частоты]({{ '/ru/docs/hardware/temperatures/' | relative_url }}) |
| Вылеты или аппаратные ошибки | Верни штатные параметры и [проведи диагностику]({{ '/ru/docs/troubleshooting/diagnose/' | relative_url }}) |

Общая загрузка CPU может быть низкой даже при ограничении процессором. GPU Busy в PresentMon — время работы GPU в миллисекундах, а не процент загрузки. Сравни несколько метрик перед выводом.

[Методика тестирования]({{ '/ru/docs/benchmarks/methodology/' | relative_url }}) · [Описание метрик PresentMon (EN)](https://raw.githubusercontent.com/GameTechDev/PresentMon/main/README-ConsoleApplication.md)
