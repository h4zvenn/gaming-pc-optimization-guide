---
nav_order: 203
layout: doc
title: "Настройки видеокарт NVIDIA"
description: "Настройка NVIDIA App и Control Panel, Reflex, DLSS, G-SYNC и драйверов отдельно для каждой игры."
lang: ru
translation_key: hardware-nvidia
permalink: /ru/docs/hardware/nvidia/
redirect_from:
  - /ru/docs/hardware/nvidia.html
---

## Профиль игры

Используй NVIDIA App или панель управления NVIDIA. Глобальные настройки оставь штатными, изменения делай для отдельной игры.

| Параметр | Исходное значение |
| --- | --- |
| NVIDIA Reflex | On в поддерживаемых играх; при необходимости сравнить Boost |
| Режим низкой задержки | По умолчанию при Reflex; проверить без Reflex при поддержке |
| Управление электропитанием | Обычный режим; максимум производительности для игры при проблемах с частотами |
| Фильтрация текстур | Качество / по умолчанию |
| G-SYNC | Вкл. на совместимом дисплее, если нужен VRR |
| DLSS Super Resolution | Quality при ограничении GPU |
| Генерация кадров | По желанию в играх без приоритета задержки при достаточном базовом FPS |

Для VRR без разрывов сравни G-SYNC с V-Sync и лимитом ниже верхней границы герцовки. Для минимальной задержки, когда разрывы допустимы, проверь V-Sync Off. Не копируй фиксированный лимит с чужого монитора.

Сравни время кадра и температуры. При ухудшении сбрось профиль.

[Драйверы NVIDIA](https://www.nvidia.com/en-us/geforce/drivers/) · [Reflex](https://www.nvidia.com/en-us/geforce/technologies/reflex/) · [Руководство по задержке](https://www.nvidia.com/en-gb/geforce/guides/system-latency-optimization-guide/)
