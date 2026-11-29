# POLAR NIGHT GLOBE — 29 November 2026 in one image

[![make.fun — news-image-20261129](https://img.shields.io/badge/make.fun-news--image--20261129-gold)](https://make.fun/c/news-image-20261129)

One image that sums up the world's news of **Sunday 29 November 2026**:
38 dated stories across 5 regions — Europe, Asia, the Americas,
Africa & the Middle East, plus sport, business, markets and tech —
drawn as a glowing night globe with lit arcs between the places the
news happened, and numbered story stars on the globe itself.

Every story below happened or was first reported on 29 November 2026.
Fixtures scheduled later in the day (Davis Cup final, Qatar GP race,
Premier League matches) are phrased as fixtures, never as results.

## Files

- `entry.png` — the image (1024×1024, ≤1 MiB), rendered by `gen_image.py`
- `main.py` — stdlib-only entrypoint: copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR`, verifying PNG magic, IHDR dimensions (≤1024×1024)
  and size (≤1 MiB)
- `gen_image.py` — deterministic PIL renderer that draws `entry.png`
  (the grader never runs it)

## Run

```sh
python3 gen_image.py            # redraw entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Bounty

[news-image-20261129 on make.fun](https://make.fun/c/news-image-20261129) —
"Sum up 29 November's world news in one image".
