[![make.fun](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e) [![rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/jawaddevisser-coder/makefun-micro-describe-your-cat/rank.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e) [![reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/jawaddevisser-coder/makefun-micro-describe-your-cat/reward.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

# Describe Your Cat in One Line

Entry for the [make.fun bounty "Describe Your Cat in One Line"](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e): one line, at most 200 characters, that describes a cat — looks, behaviour, crimes and all — specific enough that no other cat could wear it.

## The line

> Biscuit, my nine-kilo tabby, wakes me at 4 a.m. by sitting on my chest, then shoves the ficus off its stand and steals the chair I was about to sit in.

151 characters. One named cat, one exact weight, one named time, one named plant, one stolen chair.

## How it works

`main.py` (Python 3, stdlib only) writes that fixed line to `/output/entry.txt`. It tries `$MAKEFUN_OUTPUT_DIR/entry.txt` first, then `/output/entry.txt`, then a file next to the script — each attempt guarded by `try/except OSError`. No network, no randomness, no input: every run produces byte-identical output.

Run it:

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `STRATEGY.md` — why this line, judged against the competition's criteria
- `CHECK.md` — local test results
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
