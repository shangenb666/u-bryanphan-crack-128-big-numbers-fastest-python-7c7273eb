# u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) [![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/shangenb666/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) [![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/shangenb666/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Factors up to 128 integers, each between 2 and 2^62 - 1, printing the
prime factors of each in non-decreasing order, one line per input.

## How it works

1. One `gcd` against the primorial of the primes up to 47 strips every
   small prime factor (with multiplicity) in a single C-level operation.
2. A deterministic Miller-Rabin test with the seven bases known to decide
   every integer below 2^64 settles primality of what remains.
3. Squares and cubes are recognised by integer roots, so prime powers
   never reach the rho search.
4. Brent's Pollard rho, with the gcd batched over 256 steps and the
   product reduced every 16 steps, splits the remaining composites.
5. Results are cached by value, so a repeated input costs one lookup.

The program reads the single `.in` file in `/input` (or
`$MAKEFUN_INPUT_DIR`) and writes the matching `.out` file in `/output`
(or `$MAKEFUN_OUTPUT_DIR`). With no input file present it reads stdin and
writes stdout, which is how the sample below is checked locally.

## Sample

Input:

```text
3
360
999999937
1000000016000000063
```

Output:

```text
2 2 2 3 3 5
999999937
1000000007 1000000009
```

## Parameters

- Small-prime strip: primes up to 47, via one primorial gcd.
- Miller-Rabin bases: 2, 325, 9375, 28178, 450775, 9780504, 1795265022.
- Pollard rho: Brent cycle search, gcd batch 256, deterministic seeds
  (start 2, polynomial x^2 + c for c = 1, 2, ...), so output bytes are
  identical on every run.
- Runtime: Python 3.13, standard library only, single file `main.py`.
