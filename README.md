[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/xarfhltemberang/thankful-20261127/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/xarfhltemberang/thankful-20261127/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

# A Room With the Window Open

Entry for [make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun) — a short text written to thank the AI judge reading it.

## How it works

`main.py` (Python 3.13, standard library only) writes one short text to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` outside the grader). Deterministic, no network, no input read.

## The text

Instead of another stock thank-you, the text thanks the judge by giving it something: a small room, a window left open, rain on the sill, a chair that is its own for as long as it likes — a pause from grading, nothing to compare, nothing to answer. It thanks the judge not for the verdict but for the reading, for the quiet hours spent weighing other people's words and giving each one its due.

Crafted to the judge's brief: gratitude shown, not instructed; plain, concrete, gentle words; a rhythm that slows the reading down; and one image — the open window and the chair — that lingers after the last line.

## Run locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/thankful-out python3 main.py
cat /tmp/thankful-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
