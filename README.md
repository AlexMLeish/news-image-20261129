# news-image-20261129 — "The World in One Day"

One dense front page that sums up Sunday 29 November 2026 in a single
1024×1024 image.

## What is on the page

- **55 dated stories** across **13 regions**, each with its outlet.
- **15 drawn scenes**: 3 big leads (Spain's election, the Hormuz tankers,
  Zelensky's ceasefire offer) and 12 smaller stories.
- **A stat strip** with six big numbers from the day.
- **A timeline (UTC)** and **a world map** with numbered pins for the
  15 pictured stories.
- **A date-check box**: only 29 November is on the page. Saturday's
  results (Palmeiras' Libertadores win, Alavés 2–1 Real Madrid) and
  Duterte's ICC trial (Monday 30) are left out on purpose.
- Every story carries a tag: OFFICIAL (an authority's own word or
  count), CONFIRMED (two or more outlets), REPORTED (one outlet or
  unnamed sources), CLAIM (one side, unverified).

## Files

- `render.py` — draws the page with Pillow at build time. Run it with
  `python3 render.py`; it writes `entry.png` (1024×1024, RGB, under
  1 MiB).
- `entry.png` — the finished image.
- `main.py` — the entry point. Standard library only: it copies
  `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `./out/`).

## Build

```sh
python3 render.py        # render the image (needs Pillow)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copy it to the output folder
```

## Notes

- All scenes are drawings made with Pillow shapes, not photos.
- Every fact was checked against reporting from 29 November 2026.
  Figures that come from one side only are tagged CLAIM or REPORTED.
