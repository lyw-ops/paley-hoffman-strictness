# Strictness of the Hoffman Bound for Theta on Paley Neighborhoods

**[Yuwei Lyu](https://github.com/lyw-ops) · Working draft · 22 December 2026 · revised 24 December 2026**

[Paper](paper/main.pdf) · [LaTeX](paper/main.tex) · [Source comparisons](PROVENANCE.md) · [Review notes](REVIEW.md) · [How to cite](#how-to-cite) · [DOI 10.5281/zenodo.25588349](https://doi.org/10.5281/zenodo.25588349)

**Revision of 24 December 2026.** The [paper](paper/main.pdf) in this repository is a revised draft. It clarifies the notation for theta, relates the result to the companion draft on Fourier certificates, and notes why the reduction argument does not extend directly to nonsquare prime powers. The theorem, its proof and the finite verification are unchanged. The DOI and the citation below identify the version of 22 December 2026. A separate AI review checked the changes and found no mathematical error. Human review is pending.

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

## Review scope

The [22 December manuscript](https://github.com/lyw-ops/paley-hoffman-strictness/blob/e64d7829649530fdf28ff30d6d74c96ecbb55d98/paper/main.pdf) received a two-stage independent AI review and a separate technical replay. The [reviewed files](https://github.com/lyw-ops/paley-hoffman-strictness/tree/e64d7829649530fdf28ff30d6d74c96ecbb55d98) are preserved at revision `e64d782`. The finite verification covered all 1,356 eligible primes through 24,649. The proof of strictness for larger primes uses an analytic argument. Neither part gives a uniform relative gain. The [source comparison](PROVENANCE.md) records the overlap with earlier work. Priority remains unresolved and human review is pending.

## How to cite

Yuwei Lyu. *Strictness of the Hoffman Bound for Theta on Paley Neighborhoods*. Working draft, 22 December 2026. Zenodo. [doi:10.5281/zenodo.25588349](https://doi.org/10.5281/zenodo.25588349).

The DOI identifies the version of 22 December 2026. The Zenodo record holds the same PDF as [the reviewed revision `e64d782` of this repository](https://github.com/lyw-ops/paley-hoffman-strictness/blob/e64d7829649530fdf28ff30d6d74c96ecbb55d98/paper/main.pdf), byte for byte.

[BibTeX](CITATION.bib) · [Citation metadata](CITATION.cff)

```bibtex
@misc{lyu2026hoffman,
  author = {Lyu, Yuwei},
  title = {Strictness of the {Hoffman} Bound for Theta on {Paley} Neighborhoods},
  year = {2026},
  month = dec,
  publisher = {Zenodo},
  note = {Preprint, working draft, 22 December 2026},
  doi = {10.5281/zenodo.25588349},
  url = {https://doi.org/10.5281/zenodo.25588349}
}
```

## License

The manuscript and LaTeX source use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original code, including the Makefile, uses the MIT License. See [LICENSE](LICENSE). AI systems contributed to research, verification, literature comparison and drafting. Human mathematical review is pending.
