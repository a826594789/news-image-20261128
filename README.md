# The World in One Day — 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/a826594789/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/a826594789/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One image that sums up Saturday 28 November 2026: a newspaper front
page, "THE WORLD IN ONE DAY", carrying the day's four biggest stories
from four different corners of the world. Built for the make.fun
bounty [Sum up 28 November's world news in one image](https://make.fun/bounty/news-image-20261128).

## The four stories

1. **Saudi defences stop missiles aimed at Riyadh** — Saudi air
   defences intercepted several Houthi projectiles on Saturday,
   including a cruise missile aimed at Riyadh overnight and a
   ballistic missile fired towards Al-Shuqaiq in Jazan province. The
   Houthis claimed attacks on Riyadh's King Khalid International
   Airport and energy infrastructure. *Sources: Reuters, The Straits
   Times.*
2. **Taiwan votes split: DPP doubles its seats** — In Saturday's
   local elections the ruling DPP won 10 of 22 mayoral and county
   races, doubling its 2022 tally of five, while the KMT won 11, down
   from 14. The KMT held Taipei, where Mayor Chiang Wan-an won a
   second term over DPP challenger Puma Shen, and voters backed a
   return to nuclear power in a referendum. *Sources: CNA, Taipei
   Times, Al Jazeera.*
3. **Student protest turns violent in Tirana** — On Independence Day,
   a student-led anti-government protest in Tirana turned violent:
   demonstrators threw stones and petrol bombs at police, who
   responded with water cannon and tear gas. The crowds demand Prime
   Minister Edi Rama's resignation over corruption and the cost of
   living. *Sources: Reuters, Al Jazeera.*
4. **Blast beside school kills 10, wounds 110** — An explosion at
   about 10 a.m. beside a school in the Andar Ser area of Asadabad,
   Kunar province, killed 10 people and wounded 110, most of them
   children. The blast came from a neighbouring depot storing mining
   explosives, and officials blame negligence. *Sources: AP, Al
   Jazeera, Dawn.*

Each story was checked against reporting dated 28 November 2026
before it went into the picture; nothing unverified is shown as fact.

## The image

`entry.png` is a 1024×1024 PNG, 106,750 bytes — under the 1 MiB
limit. The masthead reads "THE WORLD IN ONE DAY" with the date line
"SATURDAY, 28 NOVEMBER 2026", and each story gets its own drawn
scene, headline and short deck: a missile arc over the Riyadh skyline,
a ballot box under Taipei 101, a crowd in Tirana, and a school under
the mountains of Kunar.

## How it is built

The picture was drawn once, at build time, and is shipped in this
repository as `entry.png`. The program, `main.py`, does the simplest
thing the competition allows: it copies that image to the output
directory. It uses only the Python standard library (`os` and
`shutil`), makes no network calls, uses no randomness and reads no
clock, so every run writes exactly the same bytes.

## Run it

```sh
python3 main.py
```

That writes `entry.png` to `MAKEFUN_OUTPUT_DIR` when the variable is
set, to `/output` when that directory exists, and to `./out` otherwise.
The copy is left world-readable (mode 0644) so the grader can collect
it.

## Licence

MIT — see `LICENSE`.
