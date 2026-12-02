---
nav_order: 29
layout: doc
title: "Источники и доказательства"
description: "Иерархия источников, проверка технических утверждений и маркировка рекомендаций."
lang: ru
translation_key: sources
permalink: /ru/docs/knowledge-base/sources/
applicable_to: Все руководства проекта
redirect_from:
  - /ru/docs/sources.html
---

Каждую рекомендацию следует связывать с официальной документацией, воспроизводимыми замерами или явно обозначенным сообщением сообщества.

## Уровни источников

| Уровень | Источник | Применение |
| --- | --- | --- |
| 1 | Документация производителя, спецификации, журнал обновлений | Подтверждение заявленных функций и требований |
| 2 | Воспроизводимые измерения с описанной методикой | Подтверждение результатов в указанных условиях |
| 3 | Независимые обзоры с тестами | Дополнительное подтверждение |
| 4 | Форумы, видео и социальные сети | Гипотеза для проверки, не доказательство |

## Основные источники

- [Microsoft Learn: Windows](https://learn.microsoft.com/en-us/windows/) и [состояние обновлений](https://learn.microsoft.com/en-us/windows/release-health/).
- [Жизненный цикл Windows 10](https://learn.microsoft.com/en-us/lifecycle/products/windows-10-home-and-pro).
- [Sysinternals](https://learn.microsoft.com/en-us/sysinternals/).
- [NVIDIA](https://www.nvidia.com/en-us/drivers/), [AMD](https://www.amd.com/en/support/download/drivers.html), [Intel](https://www.intel.com/content/www/us/en/download-center/home.html).
- [PresentMon](https://github.com/GameTechDev/PresentMon), [CapFrameX](https://www.capframex.com/).
- Документация материнской платы, процессора и официальные обновления конкретной игры.

## Как проверять рекомендации

1. Уточни версию Windows, драйвера, игры или BIOS.
2. Прочитай первоисточник.
3. Отделяй описание функции от результата измерения.
4. Изменяй одну настройку за раз и фиксируй условия проверки.
5. Если утверждение не подтверждено, не выдавай его за проверенный результат.

Дата проверки источника не равнозначна результатам собственного бенчмарка. См. [методику]({{ '/ru/docs/benchmarks/methodology/' | relative_url }}) и [шаблон замеров]({{ '/ru/docs/benchmarks/benchmark-templates/' | relative_url }}).

## Сообщить об ошибке

Если источник устарел или рекомендация не подтверждена, [создай issue]({{ site.data.links.new_issue }}) со ссылкой на более точный источник.

[Английская версия]({{ '/docs/knowledge-base/sources/' | relative_url }}).
