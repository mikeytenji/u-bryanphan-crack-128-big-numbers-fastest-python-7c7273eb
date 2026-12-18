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

- Small factors are stripped in one batch: powers of two by bit
  tricks, then a batch-gcd of every remainder against the primorial
  of all primes up to 50000 (embedded as a hex literal) using a
  remainder tree — product tree of the remainders, primorial reduced
  modulo the root, remainders pushed down to the leaves. Each gcd is
  the product of the distinct small primes dividing that input; it
  is split by trial division up to 2000 plus plain rho, and each
  prime is divided out with its full multiplicity. Identical inputs
  are factored once. Afterwards no remainder or subfactor has a
  prime factor up to 50000, so anything at most 50000^2 is prime
  with no primality test at all.
- A perfect-square check (`isqrt`) splits prime squares instantly
  instead of leaving them to rho.
- Primality is deterministic: size-adaptive proven Miller-Rabin base
  sets below 2152302898747, and above that Miller-Rabin bases
  (2, 325) followed by a strong Lucas test (Q = 1, V-ladder, Jacobi
  symbol implemented directly), with extra Miller-Rabin bases as a
  fallback — so strong pseudoprimes and Carmichael numbers are
  still judged composite. Results are cached per value. Built-in
  `pow` does the modular exponentiation in C.
- Composites first get a short Fermat probe (8 steps) that catches
  semiprimes with close factors, then one Pollard p-1 stage per
  group. The rest are factored together with a packed Pollard-Brent
  search: six moduli at a time (largest first) are multiplied into
  one packed modulus and a single Brent iteration modulo the product
  advances every component at once, with the gcd batched every 128
  steps. Reducing the packed state modulo a divisor of the product
  is exactly the state of the remaining components, so each
  component that splits is dropped and the product shrinks mid-run;
  a component whose whole modulus divides the batch product is
  isolated by backtracking its own sequence. Subfactors are
  reclassified and repacked until every factor is prime, with plain
  Pollard-Brent as the fallback for a degenerate polynomial.
