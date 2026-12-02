---
nav_order: 19
layout: doc
title: "Исходные настройки по оборудованию"
description: "Ориентиры и стартовые настройки для распространённых конфигураций NVIDIA, AMD и Intel."
lang: ru
translation_key: common-builds-quick-cards
permalink: /ru/docs/hardware/build-examples/
redirect_from:
  - /ru/docs/17-common-builds-quick-cards.html
---

Выбери свою платформу. Это исходные варианты настройки, а не протестированные сборки или универсальные пресеты.

| Платформа | Что проверить сначала |
| --- | --- |
| Ryzen + GeForce | Драйвер чипсета, стабильность RAM, Reflex и профиль игры |
| Ryzen + Radeon | Чипсет, RAM, Smart Access Memory при поддержке, профиль Adrenalin |
| Intel Core + GeForce | Штатные лимиты Intel, RAM, профиль NVIDIA |
| Intel Core + Arc | Поддерживаемая прошивка, Resizable BAR, драйвер Arc |
| Встроенная графика | Объём общей памяти, масштаб рендера, качество графики |
| Игровой ноутбук | Питание от сети, охлаждение, выбор GPU |

Не копируй напряжения, лимиты мощности и FPS с чужой сборки. Открой [гайд по оборудованию]({{ '/ru/docs/hardware/' | relative_url }}) и [проверь результат]({{ '/ru/docs/benchmarks/methodology/' | relative_url }}).
