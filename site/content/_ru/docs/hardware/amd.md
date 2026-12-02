---
nav_order: 201
layout: doc
title: "AMD Ryzen и Radeon"
description: "Безопасная настройка профилей памяти, лимитов процессора, Adrenalin, Anti-Lag, FSR, FreeSync и Smart Access Memory."
lang: ru
translation_key: hardware-amd
permalink: /ru/docs/hardware/amd/
redirect_from:
  - /ru/docs/hardware/amd.html
---

## Процессоры Ryzen

Начни со штатных параметров платы. Установи драйвер чипсета, проверь расположение модулей RAM и отдельно протестируй поддерживаемый EXPO. Не меняй PBO и Curve Optimizer без измеренного ограничения CPU. Универсального отрицательного смещения для всех экземпляров процессора нет.

## Видеокарты Radeon

Открой AMD Software: Adrenalin Edition и выбери профиль игры.

| Параметр | Исходное значение |
| --- | --- |
| Anti-Lag | Проверить в поддерживаемых играх; предпочесть встроенную функцию задержки, если есть |
| Radeon Chill / лимит FPS | Только если ограничение нужно для твоей цели |
| FreeSync | Включить на совместимом мониторе и в драйвере, проверить синхронизацию |
| FSR | Начать с Quality при ограничении GPU |
| Генерация кадров | Для плавности изображения, не замена высокому базовому FPS |
| Настройка частот GPU | По умолчанию до получения стабильной базы |

Используй Smart Access Memory при поддержке. Не совмещай функции задержки и ограничения кадров без проверки совместимости. При проблемах сбрось профиль игры.

[Драйверы AMD](https://www.amd.com/en/support/download/drivers.html) · [Настройки Adrenalin](https://www.amd.com/en/resources/support-articles/faqs/dh3-012.html) · [Руководство Ryzen Master](https://docs.amd.com/r/en-US/68886-ryzen-master-user-guide/System?tocId=BVoaYyqzV4ETxI1wzCawqw)
