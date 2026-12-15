[![make.fun](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/Hagai17/crack128-dec15/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/Hagai17/crack128-dec15/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

# Crack 128 Big Numbers: Fastest Python Factorer

Factors up to 128 integers below 2^62, least CPU wins. `main.py` reads the
single `.in` file from `MAKEFUN_INPUT_DIR` (fallback `/input`) and writes the
sorted prime factors, one line per input, to `MAKEFUN_OUTPUT_DIR`
(fallback `/output`).

## Approach

- **Batch trial division.** The product of all primes up to 20,000 is embedded
  as hex. For groups of 16 inputs, one C-level big-int reduction of that
  primorial modulo the group's product, then a gcd per input, reveals every
  prime factor up to 20,000 of every input at once — no per-prime Python loop.
- **Cheap primality.** A remaining cofactor at most 20,000^2 must be prime.
  Larger cofactors get exact square/cube checks (`math.isqrt`, rounded cube
  root verified exactly), then deterministic strong Miller-Rabin with
  size-adapted base sets (the proven 7-base set for the full 64-bit range),
  so strong pseudoprimes and Carmichael numbers are judged correctly.
- **Packed Pollard-Brent rho.** Composite cofactors are factored five at a
  time: the iteration `X -> X^2 + 1 mod N`, with `N` the product of the
  group's moduli, reduces modulo each member to that member's own rho
  sequence, so one Python loop advances five factorizations. Differences are
  batch-multiplied (unrolled 4 steps, product reduced every two steps to
  keep intermediates small) and gcd-checked every 64–128 steps, gated by a
  single `gcd(Q, N)` so coprime batches skip the per-member gcds; members
  drop out as they split and survivors continue with the reduced modulus and
  the same Brent segment state. A member whose two factors collide in one
  batch is backtracked step by step, with a plain single rho as fallback.
- Duplicated inputs are factored once; inputs below 2 yield an empty line.

Locally (Python 3.13, this machine) the public examples solve in roughly
19 / 41 / 49 / 46 ms of compute (brief / edges / practice / full), and
grade-local passes all four cases.
