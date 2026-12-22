# makefun-even-square-sum

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-ff69b4)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![make.fun reward](https://img.shields.io/badge/make.fun-%242%20reward-blue)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![make.fun entry](https://img.shields.io/badge/make.fun-entry-green)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty [First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

`main.py` reads every `/input/*.in` file (one integer `n` per file), computes the exact sum `2^2 + 4^2 + ... + (largest even <= n)^2` using the closed form `4*m*(m+1)*(2*m+1)//6` with `m = n//2`, and writes each result to the matching `/output/*.out` file.

`solution.py` exposes the same computation as `sum_even_squares(n)`.

Licensed under the MIT License; see `LICENSE`.
