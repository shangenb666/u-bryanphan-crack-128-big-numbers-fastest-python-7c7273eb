"""Factor up to 128 integers below 2^62, fastest-first.

Reads the single case file in /input (or $MAKEFUN_INPUT_DIR) and writes the
matching .out file in /output (or $MAKEFUN_OUTPUT_DIR). With no input file
present it reads stdin and writes stdout, for local sample checks.

Method: one gcd against a primorial strips every prime factor up to 47,
deterministic Miller-Rabin (seven bases known to decide every number
below 2^64) settles primality, squares and cubes are taken out by integer
roots, and Brent's Pollard rho with a batched gcd splits what is left.
Results are cached, so repeated inputs cost one lookup.
"""

import os
import sys
from math import gcd, isqrt

SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
PRIMORIAL = 1
for _p in SMALL:
    PRIMORIAL *= _p
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Deterministic Miller-Rabin; exact for every n below 2^64.

    Callers only pass numbers with no prime factor up to 47 (the primorial
    strip ran first, and every divisor inherits that), so no trial
    division is repeated here.
    """
    if n < 2:
        return False
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    """Brent's Pollard rho: one nontrivial factor of composite n."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        m = 256
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                take = m if m < r - k else r - k
                for i in range(take):
                    y = (y * y + c) % n
                    q *= x - y
                    if i & 15 == 15:
                        q %= n
                q %= n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def perfect_power(n):
    """Return (base, exponent) if n is a perfect power, else None."""
    root = isqrt(n)
    if root * root == n:
        return root, 2
    # Cubes only beyond squares: a higher power of a prime above 47 has a
    # small enough base that Pollard rho finds it in a few hundred steps,
    # and a composite exponent is a square or a cube of a smaller base.
    r = round(n ** (1.0 / 3.0))
    for cand in (r - 2, r - 1, r, r + 1, r + 2):
        if cand > 1 and cand * cand * cand == n:
            return cand, 3
    return None


def split(n, out):
    """Append the prime factors of n (with multiplicity) to out."""
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    pp = perfect_power(n)
    if pp is not None:
        base, exp = pp
        sub = []
        split(base, sub)
        out.extend(sub * exp)
        return
    d = pollard(n)
    split(d, out)
    split(n // d, out)


def factor_line(n, cache):
    line = cache.get(n)
    if line is not None:
        return line
    factors = []
    rest = n
    g = gcd(rest, PRIMORIAL)
    while g > 1:
        for p in SMALL:
            while rest % p == 0:
                factors.append(p)
                rest //= p
        if rest == 1:
            break
        g = gcd(rest, PRIMORIAL)
    if rest > 1:
        split(rest, factors)
    factors.sort()
    line = " ".join(map(str, factors))
    cache[n] = line
    return line


def solve(data):
    nums = data.split()
    if not nums:
        return ""
    count = int(nums[0])
    cache = {}
    lines = [factor_line(int(tok), cache) for tok in nums[1:1 + count]]
    return "\n".join(lines) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            pass
        out_path = os.path.join(out_dir, name[:-3] + ".out")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
