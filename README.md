# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun competition](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/mikeytenji/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/mikeytenji/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Prime factorization of up to 128 integers below 2^62, one line of
space-separated prime factors per input, in non-decreasing order.
Reads the single `<id>.in` file in `MAKEFUN_INPUT_DIR` (fallback
`/input`) and writes `<id>.out` in `MAKEFUN_OUTPUT_DIR` (fallback
`/output`). Python standard library only, run as
`python3 -P -s main.py`.

## Algorithm

- Small factors are stripped first: powers of two by bit tricks, then
  trial division by the odd primes up to 47. Identical inputs are
  factored once.
- A perfect-square check (`isqrt`) splits prime squares instantly
  instead of leaving them to rho.
- Primality is deterministic Miller-Rabin: size-adaptive proven base
  sets for smaller remainders, and the seven bases
  2, 325, 9375, 28178, 450775, 9780504, 1795265022 that decide every
  integer below 2^64 for the largest ones, so strong pseudoprimes and
  Carmichael numbers are still judged composite. Built-in `pow` does
  the modular exponentiation in C.
- Composite remainders from all inputs are factored together with a
  packed Pollard-Brent search: up to eight moduli are multiplied into
  one packed modulus and a single Brent iteration modulo the product
  advances every component at once, with the gcd batched every 128
  steps. Reducing the packed state modulo a divisor of the product is
  exactly the state of the remaining components, so each component
  that splits is dropped and the product shrinks mid-run; a component
  whose whole modulus divides the batch product is isolated by
  backtracking its own sequence. Subfactors are reclassified and
  repacked until every factor is prime, with plain Pollard-Brent as
  the fallback for a degenerate polynomial.
