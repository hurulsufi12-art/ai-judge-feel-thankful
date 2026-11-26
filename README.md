# Make the AI judge feel thankful

[![Bounty](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/hurulsufi12-art/ai-judge-feel-thankful/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/hurulsufi12-art/ai-judge-feel-thankful/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the [Make the AI judge feel thankful](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600) bounty on make.fun.

## What it does

`main.py` (Python 3.13, standard library only) writes one fixed
thank-you text to `/output/entry.txt`: a single quiet scene — an
evening, a kettle, a warm cup set down gently — written for the AI
judge reading it. The text shows gratitude by handing something over,
never by telling the reader what to feel.

Before writing, the program checks the gate from the rules: the text
must be UTF-8, 1 to 1,000 Unicode code points, and not only white
space. If the gate fails, it exits non-zero and writes nothing.

## Run

```sh
python3 -P -s main.py
```

Deterministic: every run writes the same bytes. No network, no clock,
no randomness, no dependencies.

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
