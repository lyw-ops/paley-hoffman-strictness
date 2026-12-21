# Strictness of the Hoffman Bound for Theta on Paley Neighborhoods

**[Yuwei Lyu](https://github.com/lyw-ops) · Working draft · 22 December 2026**

[Paper](paper/main.pdf) · [LaTeX](paper/main.tex) · [Source comparisons](PROVENANCE.md) · [Review notes](REVIEW.md)

For a Paley graph of order $q$ let $G_q$ be the graph on the neighbors of zero. Its cliques are bounded by ordinary Lovász theta of the complement. Put $n=(q-1)/2$ and let $-L$ be the least eigenvalue of the adjacency matrix of that complement.

For primes $p$ congruent to 1 modulo 4, the draft proves

$$
\vartheta(\overline{G_p}) < \frac{nL}{n/2+L}
\qquad (p\ge 13).
$$

At 13 the neighborhood is a six-cycle. The two sides are 2 and 12/5. At 5 they coincide at 1. At every odd square prime power $q=r^2$ both sides equal $r-1$. These are finite comparisons with the actual least eigenvalue. A fixed relative improvement and [Conjecture 26](https://arxiv.org/pdf/2603.29571v1#page=9) remain open in this work.

## Reproduce the proof computation

Run from the repository root with Python 3.8 or later. The check needs no packages, network, solver, floating-point computation or external data.

```sh
python3 -B scripts/check.py
make verify
```

The [checker](scripts/check.py) recomputes the entire finite part of Section 5. The first command prints the result. The second compares the recomputed output with [the reference transcript](results.txt) using `diff`. Each size dictionary maps the number of nonconstant columns in a block to its frequency. One constant column is added to every matrix before testing rank.

- Of 1,356 primes through 24,649, 1,347 pass the signed binomial sieve.
- The remaining nine give 111 modular blocks. All 110 above order five have full column rank. The deficient block at five agrees with the direct equality proof.
- The argument for primes above 24,649 and the square-order proof are analytic and independent of the script.

## Rebuild the paper

Use Make, a POSIX shell, `cmp`, `diff`, and pdfLaTeX with the packages listed in the preamble, including newpx, microtype and booktabs. The reference build used pdfTeX 1.40.27 (TeX Live 2025) and Python 3.15.2.

```sh
make clean
make check
make pdf
```

`clean` removes generated build files and keeps the reference PDF. `check` reruns the computation and builds in `build/` with a fixed clock, then compares the resulting PDF byte for byte with the reference. TeX engines, package versions and fonts can affect bytes. For a different toolchain, `make build` produces a PDF without replacing the reference. `make pdf` replaces the local copy in `paper/` with a fresh build.

## Credit and license

Please credit Yuwei Lyu, *Strictness of the Hoffman Bound for Theta on Paley Neighborhoods*, working draft (2026), [intended project repository](https://github.com/lyw-ops/paley-hoffman-strictness).

The manuscript and LaTeX source use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original code, including the Makefile, uses the MIT License. See [LICENSE](LICENSE). AI systems contributed to research, verification, literature comparison and drafting. Human mathematical review is pending.
