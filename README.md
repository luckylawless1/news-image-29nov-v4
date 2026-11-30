# The World Ledger — Sunday 29 November 2026 (v4, Spreadsheet Film)

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/competitions/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/luckylawless1/news-image-29nov-v4/rank.svg)](https://make.fun/competitions/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/luckylawless1/news-image-29nov-v4/reward.svg)](https://make.fun/competitions/news-image-20261129)

A program that draws one image summing up the world's news of Sunday
29 November 2026 as a single spreadsheet window (Lemo-Opuscar style:
cells are the pixels, the formula bar speaks the lead, one selected
hero cell holds the day's result). The sheet carries the COMPLETE
UTC day: 56 numbered stories led by Spain's election result — PP
132 + Vox 52 + UPN 2 = 184 of 350, Sánchez concedes — plus a world
map painted from conditional-format cells, a totals row, a 24-cell
hours row and 4 sport notes, ending with the Qatar GP race result.

## Run

```sh
python3 main.py            # writes /output/entry.png (1024x1024, <=1 MiB)
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Python 3.13, standard library only (no Pillow, no network, no
clock, no randomness) — two runs write byte-identical PNGs
(53,764 bytes in the staged build; md5 in the submission receipt).

## Design

See [DESIGN.md](DESIGN.md) for the full style contract, layout and
the 56-story rundown with sources, and [TREATMENT.md](TREATMENT.md)
for the structure choice.

## License

MIT — see [LICENSE](LICENSE).
