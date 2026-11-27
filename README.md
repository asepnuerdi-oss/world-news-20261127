# The World in One Image — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/asepnuerdi-oss/world-news-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/asepnuerdi-oss/world-news-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

An entry for the make.fun bounty **"Sum up 27 November's world news in one
image"**.

`main.py` (Python 3.13, standard library only) writes the bundled artwork
`world-news-2026-11-27.png` to `/output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR/entry.png` when set). The output is a byte-for-byte
copy of the stored image, so every run produces identical bytes. No network
access is used.

The image sums up Friday 27 November 2026:

- **Middle East / Kuwait (lead)** — A drone hits an air-defence site in
  Kuwait, killing two Italian defence technicians who maintained its radar
  kit. Kuwait and Italy blame Iran; Tehran denies it and calls the attack
  a "false flag".
- **Ukraine war / Diplomacy** — Trump tells Putin to end the aggression in
  Europe, widening the peace push after Russian jets crossed into Polish
  airspace.
- **Asia / Korea** — North Korea "suspends" arms aid to Russia, halting
  missile and shell deliveries after a row with Moscow over Seoul.
- **Europe / Economy** — Pablo Hernández de Cos is picked as the next ECB
  chief, succeeding Lagarde on 7 February as eurozone inflation runs at 4%.
- **Africa / Health** — Congo Ebola cases pass 12,000: 12,021 cases and
  5,904 deaths in the fastest-growing Ebola outbreak on record, with
  fighting blocking the aid teams.
- **Also today** — a fuel tanker fire near Cairo kills at least 31; Britain
  contacts 100,000 veterans in its first recall drive since the Cold War;
  US allies reject the new tariff plan on 14 economies.

The artwork was drawn programmatically (Python + Pillow) from the day's
wire reports (Reuters, AP, BBC, CNN, Washington Post, UNCTAD). See
`NEWS_SOURCES.md` for the source headline behind every panel.

## Run

```bash
python3 main.py   # writes /output/entry.png (1024x1024 PNG, < 1 MiB)
```

## License

MIT — see `LICENSE`.
