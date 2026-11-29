[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/a826594789/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/a826594789/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Day — 28 November 2026

A single front page that sums up 28 November 2026 in four stories, made
for the [make.fun bounty](https://make.fun/bounty/news-image-20261128)
"Sum up 28 November's world news in one image".

## The four stories

### 1. Saudi defences stop missiles aimed at Riyadh

Saudi air defences stopped several Houthi projectiles on Saturday: a
cruise missile aimed at Riyadh overnight, and a ballistic missile fired
at Al-Shuqaiq in Jazan. The Houthis claimed airport and energy strikes.

*Source: Reuters*

### 2. Taiwan votes split: DPP doubles its seats

In Saturday's local elections the ruling DPP won 10 of 22 mayoral and
county races, doubling its 2022 tally of five, while the KMT won 11,
down from 14. The KMT held Taipei, where Chiang Wan-an won a second
term. Voters also backed the nuclear-referendum proposal.

*Sources: CNA, Taipei Times, Al Jazeera*

### 3. Student protest turns violent in Tirana

On Independence Day, a student-led protest in Tirana turned violent:
demonstrators threw stones and petrol bombs at police, who answered
with water cannon and tear gas. Crowds demand PM Edi Rama quit over
corruption and living costs.

*Sources: Reuters, Al Jazeera*

### 4. Blast beside school kills 10, wounds 110

An explosion at about 10 a.m. beside a school in the Andar Ser area of
Asadabad, Kunar province, killed 10 people and wounded 110, most of
them children. The blast came from a mining explosives depot; officials
blame negligence.

*Sources: AP, Al Jazeera, Dawn*

## How it is built

The front page is the file `entry.png` (1024×1024, under 1 MiB) in this
repository. `main.py` copies that image to the output directory — that
is all it does. It uses only the Python standard library (`os` and
`shutil`), makes no network calls, uses no randomness and no
timestamps, so every run produces exactly the same file.

## Run it

```sh
python3 main.py
```

It writes `entry.png` to `MAKEFUN_OUTPUT_DIR` when that variable is
set, otherwise to `/output` if it exists, otherwise to `./out`.

## Licence

MIT — see `LICENSE`.
