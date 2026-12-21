# Review notes for the working draft

**Author-side status, 22 December 2026.** Human mathematical review and formal verification are pending. This note records the preparation checks. It makes no peer review, endorsement or priority claim.

Earlier AI-assisted work supplied the argument and an earlier computational audit. A fresh implementation uses direct modular inverses, exhaustive order checks for the small rank tests and incremental row elimination. The current manuscript and program require their own independent assessment. Earlier checks of related material do not certify this version.

## What to inspect

1. Sections 1–2 use the complement, ordinary signed rows, every forbidden pair and the self-inverse mode once. A nonzero kernel alone does not imply equality.
2. Section 3 gives the Jacobi modulus proof for nontrivial factors and product. It treats all odd square orders via the subfield and uses a strict diagonal dominance inequality.
3. Section 4 uses prime-field binomial reduction at every unit, the allowed conjugation of one lift and a count of both lifts per character. The Aoki comparison is historical context. The proof of the bound 78 is independent of that classification.
4. Section 5 requires the full prime enumeration through 24,649. A modular collision only enlarges a candidate block. A nonzero minor survives in the direction from modular rank to complex rank. See [the executable check](scripts/check.py) and [reference output](results.txt). The only deficient block is at order five, which has a direct equality proof.
5. Section 6 bounds a nonzero field norm. The estimate permits a vanishing relative gain. No spacing law for near-minimum eigenvalues is assumed.

The author-side checks cover a clean three-pass pdfLaTeX build, a fresh comparison with the reference PDF, visual inspection of all seven pages and a rerun of the exact finite computation. The [source comparison](PROVENANCE.md) lists the versions and unresolved priority questions.
