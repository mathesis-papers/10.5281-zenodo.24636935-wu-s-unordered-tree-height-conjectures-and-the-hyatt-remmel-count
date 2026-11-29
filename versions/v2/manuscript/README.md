# Wu's unordered tree-height conjectures and the Hyatt–Remmel count

Build the two-author note with `tectonic note.tex` (Tectonic 0.17.0), or run
`pdflatex note.tex` twice with Latin Modern and the packages named in the file.
The bibliography is built into the LaTeX source.

Download Andrew Howroyd's tables for [OEIS A358588](https://oeis.org/A358588/b358588.txt)
and [OEIS A358587](https://oeis.org/A358587/b358587.txt), then run
`python3 verify.py b358588.txt b358587.txt`. The script enumerates ordered trees
and their unordered classes through 11 vertices. It compares both series
and recurrences and the ordered binomial formula with the corresponding
tables through 200 vertices. The note gives the proofs for all sizes.
[A358588.result](https://github.com/the-omega-institute/trureturing/blob/575613e5379eb87fe3864e153865315d22e76dbf/D5/S3/Combinatorics/OrderedTrees/A358588.lean#L180)
proves the cardinality statement, generating function, initial values and
recurrence in Lean. [LeafGapCount.count_eq_sum](https://github.com/the-omega-institute/trureturing/blob/575613e5379eb87fe3864e153865315d22e76dbf/D5/S3/Combinatorics/OrderedTrees/LeafGapCount.lean#L302)
proves the ordered binomial formula in gap coordinates. Corollary 2 gives
the written proof of the unordered formulas.

The ordered formulas follow from Hyatt and Remmel's refined count
([arXiv:1208.1052v1](https://arxiv.org/abs/1208.1052v1), Theorem 10).

The note is licensed CC BY 4.0.
