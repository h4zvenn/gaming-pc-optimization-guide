---
nav_order: 104
layout: doc
title: "VALORANT"
description: "Настройки VALORANT, совместимость с Vanguard, задержка и рекомендации по соревновательной производительности."
lang: ru
translation_key: game-valorant
permalink: /ru/docs/games/valorant/
redirect_from:
  - /ru/docs/games/valorant.html
---

## Настройки видео

| Параметр | Стартовый вариант для соревновательной игры |
| --- | --- |
| Режим экрана | Полноэкранный; при необходимости сравнить безрамочный |
| Разрешение | Родное; снижать при ограничении GPU или по предпочтению |
| Multithreaded Rendering | Вкл., если доступно |
| Качество материалов, деталей и интерфейса | Низкое |
| Качество текстур | Низкое или среднее с учётом VRAM |
| V-Sync | Выкл. для минимальной задержки; VRR без разрывов настроить отдельно |
| NVIDIA Reflex | On; сравнить On + Boost |
| Сглаживание | None или MSAA 2x; сравнить чёткость и FPS |
| Bloom, Distortion, Vignette, Cast Shadows | Выкл., если не нужны |

Это стартовые параметры, а не проверенный оптимум для любого ПК. Raw Input Buffer удалён из меню в патче 11.06: искать старый переключатель не нужно.

## FPS и диагностика

В Видео → Статистика включи Client FPS, Total Frame Time, CPU Game Time, GPU Render Time, Network RTT и Packet Loss, если доступны. Выбирай лимит кадров по повторяемым замерам; безлимитный FPS не обязателен.

Проверь результат на полигоне и в матче. Если растут только сетевые показатели, проверяй соединение, а не графику. Не отключай Vanguard; соблюдай требования Riot к TPM и Secure Boot.

[Патч Riot 11.06](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-11-06/) · [Поддержка Riot](https://support-valorant.riotgames.com/)
