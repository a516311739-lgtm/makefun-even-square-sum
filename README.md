# makefun-even-square-sum

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/a516311739-lgtm/makefun-even-square-sum/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/a516311739-lgtm/makefun-even-square-sum/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty [First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

`main.py` reads every `/input/*.in` file (one integer `n` per file), computes the exact sum `2^2 + 4^2 + ... + (largest even <= n)^2` using the closed form `4*m*(m+1)*(2*m+1)//6` with `m = n//2`, and writes each result to the matching `/output/*.out` file.

`solution.py` exposes the same computation as `sum_even_squares(n)`.

Licensed under the MIT License; see `LICENSE`.
