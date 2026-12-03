# makefun-news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/muzamilindra/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/muzamilindra/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up the world's news of **Thursday, 3 December 2026**: a single
1024x1024 PNG, laid out as a front page of six stories from six regions, each with a
short headline, a one-line context line and a pictogram, under a header that names the
day, plus a strip of four more stories the day carried.

The six lead stories, in the order the page runs them:

- **Europe** — Russian strikes killed 24 people in Ukraine; the German embassy in Kyiv was damaged.
- **United States** — the Senate passed the Epstein files bill and sent it to the President to sign.
- **East Asia** — Xi Jinping hosted Kim Jong Un in Beijing on his first state visit to China.
- **South Asia** — Nepal officially confirmed 3,915 dead from the flash flood of 26 August.
- **Middle East** — Iran threatened a regionwide response if its energy sites were struck.
- **Markets** — global stocks rallied a sixth straight session; the yen slid past 161 to the dollar.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` reads the committed `entry.png`, verifies every PNG chunk's checksum and the
gate's size limits (1 MiB, 1024x1024), and writes the picture to `out/entry.png` byte for
byte. It needs Node 22.18 or later and nothing else.

## How the picture was made

`build/render.py` draws the image from a small story list with Pillow: it is the build tool
that produced `entry.png`, kept in the repository so the picture can be regenerated, not
something the grader runs. The program the grader runs copies `entry.png` and verifies it.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
