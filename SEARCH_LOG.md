# Priority search log

Target: AutoGraphForge catalogue entry `338c86c3`, line 2424 of `results/survivors_by_touch.txt`:
`(nontrivial ∧ cubic) ⇒ triameter ≤ (5/2)·harmonic_index − 3/2`.
Dates are UTC. Only primary sources count. Result: **no earlier refutation found; search not exhaustive.**

| Date | Place / query | Result | Verdict |
|---|---|---|---|
| 2026-12-01 | `JanPastorek/AutoGraphForge` issues #1–#10 and PR #11 (list API, bodies grepped for `338c86c3`, `harmonic`) | none mention the entry; #2 (c6536f79, triameter vs 2-rainbow domination) and #5 (a12391ba, 73016628) are different entries | not refuted here |
| 2026-12-01 | `aarushbathula/graph-refutations` `code/refutations.csv`, 1,081 rows, HEAD `83485d5` (2026-11-29) | no row equal to `triameter ≤ 5/2·harmonic_index − 3/2` for cubic graphs | not refuted here |
| 2026-12-01 | GitHub code/issue/repo search: `338c86c3`, `triameter harmonic index cubic`, `AutoGraphForge triameter` | no relevant hits (noise only) | none found |
| 2026-12-01 | Repo-scoped code search for `triameter` and `338c86c3` in `advayc/autographforge-counterexamples`, `yoshi0703/ProofRush`, `rohanarun/autographforge-tree-counterexample`, `carlok/ragusa`, `Manateek1/path23` | no hits | none found |
| 2026-12-01 | Same repo-scoped search (retried after rate-limit reset) in `257-1807/eulerian-color-degree`, `257-1807/eulerian-clique-cover`, `aarushbathula/graph-refutations`; also `Families.lean`, `RESULTS.md`, `PROOF.md`, `README.md` of the latter grepped for `harmonic`/`338c86c3` | no hits (the `triameter` matches in `graph-refutations` are other entries) | none found |
| 2026-12-01 | `the-omega-institute/trureturing` issues mentioning AutoGraphForge | only #29145 (a different Pastorek question, arXiv:2609.02585) | none found |
| 2026-12-01 | Zenodo API: `338c86c3`; `triameter AutoGraphForge`; `triameter "harmonic index"` | 0 hits for the ID; unrelated triameter records (He 24670004; Dong 24660445; Zabrzeski 24681359 on saturation number vs harmonic index); Li's Graffiti³ records are about a different system | none found |
| 2026-12-01 | arXiv API: `all:AutoGraphForge`, connected-zero-forcing queries | no results returned | inconclusive |
| 2026-12-01 | Web search: `Graffiti3 Conjecture 21`, `AutoGraphForge connected zero forcing counterexample ...` etc. | nothing on this entry | none found |

Not searched: figshare, OSF, Google Scholar, Lean/mathlib-adjacent repos, forks of AutoGraphForge.
Note: other people posted AutoGraphForge refutations on 2026-11-28 to 2026-11-30, so a refutation could appear at any time.
