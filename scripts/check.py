#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Recompute the prime-field part of the finite proof using Python integers."""

from collections import Counter, defaultdict
from math import isqrt

LIMIT = 157**2


def require(statement, detail):
    if not statement:
        raise ArithmeticError(detail)


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def bound(p):
    """Count reductions of the nonconstant sign eigenvalues divided by n."""
    n = (p - 1) // 2
    counts = Counter()
    value = 1
    for a in range(1, n):
        value = -value * (n + 1 - a) * pow(a, -1, p) % p
        counts[value] += 1
    require(sum(counts.values()) == n - 1, p)
    return max(counts.values())


def generator(order, modulus):
    """Small cases only. Test the entire cycle, including the final power."""
    for x in range(2, modulus):
        if (pow(x, order, modulus) == 1 and
                len({pow(x, i, modulus) for i in range(order)}) == order):
            return x
    raise ArithmeticError((order, modulus))


def rank(rows, ell):
    """Incremental elimination. Store unit-leading rows by pivot column."""
    basis = {}
    for v in rows:
        for j in range(len(v)):
            if v[j] == 0:
                continue
            if j not in basis:
                inverse = pow(v[j], -1, ell)
                basis[j] = [(x * inverse) % ell for x in v]
                break
            v = [(x - v[j] * y) % ell for x, y in zip(v, basis[j])]
    return len(basis)


def check_ranks(p):
    n = (p - 1) // 2
    g = generator(2 * n, p)
    squares = {x*x % p for x in range(1, p)}
    minus = [i for i in range(1, n) if (1 - pow(g, 2*i, p)) % p not in squares]
    require(len(minus) == n // 2 and set(minus) == {n-i for i in minus}, p)
    ell = n + 1
    while not prime(ell):
        ell += n
    z = generator(n, ell)
    groups = defaultdict(list)
    for a in range(1, n):
        residue = sum(pow(z, a*i, ell) for i in minus) % ell
        groups[residue].append(a)
    require(sorted(a for f in groups.values() for a in f) == list(range(1, n)), p)
    require(sum(n//2 in f for f in groups.values()) == 1, p)
    for f in groups.values():
        columns = [0] + f
        matrix = [[pow(z, a*i, ell) for a in columns] for i in minus]
        actual = rank(matrix, ell)
        if p == 5:
            require(f == [1] and actual == 1 and minus == [1], (p, f, actual))
        else:
            require(actual == len(columns), (p, f, actual))
    sizes = dict(sorted(Counter(map(len, groups.values())).items()))
    print(f"p={p} g={g} ell={ell} z={z} sizes={sizes} "
          + ("rank=1 of 2" if p == 5 else "all full"))
    return len(groups)


def main():
    primes = [p for p in range(5, LIMIT + 1, 4) if prime(p)]
    residual = [p for p in primes if (2 * bound(p) + 1)**2 >= p]
    require(len(primes) == 1356, len(primes))
    require(residual == [5, 13, 17, 29, 37, 61, 73, 149, 157], residual)
    print(f"through {LIMIT}: {len(primes)} eligible, "
          f"{len(primes)-len(residual)} pass, {len(residual)} residual")
    blocks = sum(check_ranks(p) for p in residual)
    print(f"{blocks} blocks checked, {blocks-1} full, one deficient at 5")


if __name__ == "__main__":
    main()
