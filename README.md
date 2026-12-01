# Wu's unordered tree-height conjectures and the Hyatt–Remmel count

**Authors:** Haobo Ma, Wenlin Zhang

For rooted trees whose height equals their number of internal vertices, we prove Chai Wah Wu's unordered generating-function and recurrence conjectures (OEIS A358587, Formula, 15 April 2024, rev. 14) and derive his ordered analogues (OEIS A358588, Formula, 14 April 2024, rev. 12) from Hyatt and Remmel's refined count (arXiv:1208.1052v1, Theorem 10). Pruning the leaves gives a path with one extra leaf; in the unordered case, only the bottom fork has interchangeable branches.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24636936](https://doi.org/10.5281/zenodo.24636936)
- Concept DOI: [https://doi.org/10.5281/zenodo.24636935](https://doi.org/10.5281/zenodo.24636935)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [oeis-a358588-ordered-rooted-trees](https://mathesis-omega-research.apps.chrono-ai.fun/papers/oeis-a358588-ordered-rooted-trees?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Wu's unordered tree-height conjectures and the Hyatt–Remmel count. Mathesis, version 2. https://doi.org/10.5281/zenodo.24636936

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/575613e5379eb87fe3864e153865315d22e76dbf/D5/S3/Combinatorics/OrderedTrees/A358588.lean#L180) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/575613e5379eb87fe3864e153865315d22e76dbf/D5/S3/Combinatorics/OrderedTrees/A358588.lean#L180) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
