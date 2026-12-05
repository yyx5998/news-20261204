# The World in One Day — Friday 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/yyx5998/news-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/yyx5998/news-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Entry for the make.fun competition [“Sum up 4 December's world news in one image”](https://make.fun/bounty/news-image-20261204).

## What this is

A newspaper front page, `entry.png` (1024×1024), summing up Friday
4 December 2026 in six stories:

1. **Blast at Russia's secret nuclear city kills five** — explosion and
   fire at the Sarov nuclear-weapons research centre; five workers dead.
2. **Kyiv mall hit on third day of strikes** — a Russian strike on the
   Oasis shopping centre in Obolon kills four, a fifth person dies
   elsewhere in the capital.
3. **Syrian navy chief killed at Saudi base** — Syria's navy commander
   and three officers die; officials call it a training accident, the
   Houthis claim a missile strike.
4. **González comes home after 27 months in exile** — Edmundo González
   returns to Venezuela, greeted by María Corina Machado.
5. **The call that never happened** — Russia summons the British and
   French envoys over a purported Macron–Burnham transcript; London and
   Paris call it a fake.
6. **Trump cheers Nobel chair's ouster** — Donald Trump seizes on the
   removal of Nobel Peace Prize chair Jørgen Watne Frydnes.

## How it works

- `build_image.py` draws `entry.png` with Pillow (no network, no
  external assets, deterministic).
- `main.py` checks the image (PNG signature, IHDR 1024×1024), copies it
  to `/output/entry.png`, and verifies the copy's sha256 matches.
- `SOURCES.md` lists the news sources for every story.

## Run it

```sh
python3 build_image.py   # redraw entry.png
python3 main.py          # copy it to /output/entry.png
```

## License

MIT — see `LICENSE`.
