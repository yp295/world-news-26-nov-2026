# World News 26 November 2026 in One Image

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/yp295/world-news-26-nov-2026/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/yp295/world-news-26-nov-2026/reward.svg)](https://make.fun/bounty/news-image-20261126)

One picture that sums up Thursday, 26 November 2026 — built for the
[make.fun bounty "Sum up 26 November's world news in one image"](https://make.fun/bounty/news-image-20261126).

![World news, 26 November 2026](news.png)

## What the image shows

A front page drawn entirely in code: a serif masthead naming the day,
a timeline of the day in UTC, the day in six numbers, a breakdown of
where the news came from, a world map with the 13 lead stories pinned,
13 numbered story cards, 26 more stories in the "Also" list, a small
"More verified 26 Nov news" box beside card 13 that carries four extra
items — the gold rebound, Brent at $90.75, Nvidia halting AI server
shipments to four Southeast Asian nations, and SoftBank +7.3% /
Kioxia +12.6% — plus a date-check box that names the look-alike
stories from 25 November and the events that had not happened yet.
43 stories in total, every one of them an event of 26 November 2026,
each with its source and a CONFIRMED / OFFICIAL / REPORTED / CLAIM
label.

Two layouts were rendered and compared before this one was chosen.
The alternative gave the EU summit a half-page lead card, but it
squeezed the "Also" list into three narrow columns where most items
were cut off mid-sentence, and the shorter map crowded the European
pins together. The full-newspaper layout keeps all 26 "Also" items
readable and the map pins apart, so it is the one submitted here.

### The 13 lead stories

1. **EU summit deadlocked over €45bn Ukraine loan** — Leaders open
   a special Brussels summit on a €1,582tn budget and Ukraine
   funding. Day one ends with no deal: Hungary, Slovakia, Czechia
   and Bulgaria refuse the loan. (Reuters, CONFIRMED)
2. **Thanksgiving storm: 836,246 without power, 0 killed** — A
   nor'easter slams the US East Coast on Thanksgiving: peak 836,246
   customers out at 16:06 ET, 400+ flights cancelled. (WSJ,
   CONFIRMED)
3. **Gaza hit a third night — 10 killed, Hamas official dead** —
   Strikes into Thursday kill 10 Palestinians (AP final).
   Hamas-appointed deputy education minister Khaled Abu Nada dies
   in Deir al-Balah with his wife. (Reuters / AP, CONFIRMED)
4. **UK net migration 77,000 — lowest since 1997** — ONS: net
   migration falls to 77,000 in the year to June 2026, down 62% —
   the lowest since 1997 outside the pandemic. (Reuters, OFFICIAL)
5. **Bangchak refinery blast: 9 hurt, 3 critical** — Explosion and
   fire at Bangchak's Phra Khanong refinery in Bangkok. All units
   of the 120,000-barrel-a-day plant shut. (Reuters, CONFIRMED)
6. **Bank of Korea lifts rate to 3.25%** — A 25 bp rise, the third
   this year, as the AI chip export boom keeps inflation above
   target. Growth forecast raised to 3.9%. (Bank of Korea, OFFICIAL)
7. **Congo Ebola passes 12,000 cases — 5,904 dead** — The
   fastest-growing Ebola outbreak on record, now in 8 of 26
   provinces. Fighting near Bunia forces some responders to
   evacuate. (Reuters, OFFICIAL)
8. **Norse Atlantic halts all flights, warns of bankruptcy** — The
   budget long-haul carrier suspends every flight and warns the
   board will file for bankruptcy without emergency funding.
   (Reuters, CONFIRMED)
9. **UK–EU treaties published — 10-year exit clause** — London
   publishes two UK–EU treaties and the bill to enact them. The
   food deal's exit clause — the "Farage clause" — charges leavers
   for rebuilt border checks. (BBC, CONFIRMED)
10. **Nepal moves to declare flood missing dead — 5,500+** — Three
    months after the August flash floods, Nepal starts the legal
    process to declare the missing dead: 1,400+ killed, 5,500+
    missing. (AFP, CONFIRMED)
11. **Flinders Island fire: 14,000 ha, 6 homes lost** — A bushfire
    burns over a tenth of the island, 14,000+ ha, destroying at
    least 6 homes. Nine people and a wombat are evacuated by police
    boat. (AAP, CONFIRMED)
12. **Hong Kong marks a year since Wang Fuk Court fire** — One year
    after the blaze that killed 168, residents lay flowers and pray
    in Tai Po as the names of all 168 victims are read aloud. (AP,
    CONFIRMED)
13. **Stocks rebound as US tariffs look milder than feared** — Euro
    Stoxx 50 +1.89%, DAX ~+2.2%, Nikkei +0.86% after the new US
    tariff plan proves lighter than feared. Chip stocks lead.
    (Reuters, CONFIRMED)

### The day in numbers

- **836,246** — customers without power at the storm peak, 0 killed
- **77,000** — UK net migration, lowest since 1997
- **12,021** — Ebola cases in Congo, 5,904 dead
- **3.25%** — Bank of Korea rate, third hike of 2026
- **€1,582tn** — EU 2028–34 budget in dispute
- **14,000 ha** — Flinders Island fire, ~10% of the island

## How the entry works

`news.png` is the finished 1024×1024 image (191,594 bytes).
`main.py` is a small Python 3 program, standard library only, that
copies it byte for byte to the output path and checks the SHA-256
fingerprint before and after the copy:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png, identical to news.png
```

The image was rendered from scratch with Pillow by `build_26.py`
(kept in the working folder, not part of this repository): masthead,
strips, map, cards and every illustration are vector shapes drawn in
code. No photograph appears anywhere in it.

## Date discipline

Only events that happened, or were first reported, on 26 November
2026 are shown as that day's news. The date-check box on the image
lists the traps explicitly: stories from 25 November (the
Shenzhou-24 launch, the Cairo fuel-tanker fire, the FCC approving
SpaceX's 1m satellites, the Hera / Dimorphos crater images, the
Netanyahu Case 4000 hearing, the Savasleyka airbase strike, the
Greece general strike, the Golden Dragon drill opening, the Macy's
parade postponement decision) and the fire itself on 26 November
2025 (today is its one-year anniversary, not a new fire) — plus
events still ahead on 27 November and later (the EU summit's second
day, Black Friday, the rescheduled Macy's parade on 28 November,
the Spain election on 29 November, the Fed decision on 8–9
December).

One event is dated by its local time, as the bounty allows ("in any
time zone"): the Bangchak refinery blast happened at 14:45 Bangkok
time on 26 November, which is 07:45 UTC. The card says so plainly.

Only the one NFL result that was final at the time of building is
shown: Bears 39–35 Lions. The other two Thanksgiving games finished
after the research cutoff and are not guessed at.

## Sources

Every story was checked against its original reporting before it
went on the page: Reuters, AP, BBC, AFP, AAP, ONS, Bank of Korea,
UEFA, The Guardian, Yonhap, The National, NBC, Fox Weather, WSJ and
One Turn. Where a story first surfaced a day earlier and only gained
an update on the 26th, the card carries the update, not the older
event — the Gaza strikes, for example, are the third night in a row,
counted with the final AP toll of 10.

## License

MIT — see [LICENSE](LICENSE).

SPDX-License-Identifier: MIT
