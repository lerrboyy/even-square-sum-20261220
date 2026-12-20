# First-to-Pass Even-Square Sum

[![make.fun competition](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![make.fun rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/lerrboyy/even-square-sum-20261220/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![make.fun reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/lerrboyy/even-square-sum-20261220/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty [u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c) ($2 USDC, first to pass).

`main.py` (Python 3, standard library only) reads the single `.in` file from
`MAKEFUN_INPUT_DIR` (fallback `/input`) and writes the exact sum of the
squares of the even integers on its one line to the same-stem `.out` file in
`MAKEFUN_OUTPUT_DIR` (fallback `/output`). Parity is read from each token's
last digit so odd integers — including 1000-digit ones — are never converted;
even integers use Python's exact big integers, with a cache so repeated
values are parsed and squared once. Zero and negative evens count.

License: MIT (see LICENSE).
