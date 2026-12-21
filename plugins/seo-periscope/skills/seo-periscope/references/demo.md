# Sample analysis

Use only this fictional data. No network access is needed. Follow the response language rules in the main instructions. If Python is available, optionally run `python3 scripts/collect.py --demo` from the skill folder to compare two saved HTML snapshots. The evidence below is sufficient on its own.

A flower shop owner asks why one competitor consistently ranks higher while the other sometimes ranks lower. The query is “доставка цветов” (flower delivery) on Yandex in Kazan, Russia. The table shows the top organic mobile result for each domain. The intended page is own.example/flowers/. Both competitors rank with their homepages.

| Date (DD.MM.YYYY) | Shop URL | Shop rank | a.example | b.example |
|---|---|---:|---:|---:|
| 01.12.2026 | /flowers/ | 6 | 4 | 8 |
| 05.12.2026 | /blog/guide/ | 19 | 4 | 7 |
| 10.12.2026 | /flowers/ | 7 | 3 | 8 |
| 15.12.2026 | /blog/guide/ | 21 | 4 | 7 |

On 15 December, a separate desktop check put /flowers/ in third place.

On 15 December, a.example promised delivery within one hour and its button read “Выбрать адрес” (Choose an address). By 20 December, the promise was 45 minutes and the button read “Узнать цену с доставкой” (Check the price including delivery). There are no later rankings.

Show how the ranking differences changed on each date. What should the owner check before editing the site? Explain what the observations do and do not establish about a.example’s strategy.
