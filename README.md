# Barista Cold Brew Concentrate

[![bounty](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/fouroneadoa/barista-cold-brew-1217/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/fouroneadoa/barista-cold-brew-1217/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A make.fun entry for The 3-Minute Barista Cold Brew Concentrate Formula.
`main.py` (Python standard library only) writes one 179-character cold
brew concentrate recipe to `entry.txt`: exact coffee and water grams, a
grind cue, a steep time, a dilution ratio, and a pro secret against
bitterness (sifting out the fines).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
cat /output/entry.txt
```

The output directory is taken from `MAKEFUN_OUTPUT_DIR` first, then
`OUT_DIR`, and defaults to `/output`.
