# A cubic graph exceeds the proposed triameter bound

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24706266.svg)](https://doi.org/10.5281/zenodo.24706266)

**Result.** A connected cubic graph on 14 vertices has triameter 17, while AutoGraphForge catalogue entry
`338c86c3` (line 2424 of `results/survivors_by_touch.txt`, https://github.com/JanPastorek/AutoGraphForge)
requires `triameter(G) <= (5/2)·H(G) − 3/2 = 16`. An infinite family (excess `k` on `4k+10` vertices) and a
planar triangle-free family (violating for `k >= 13`) are included. A `geng` census shows the 14-vertex graph is the
only violator among connected cubic graphs of order at most 14.

Note: [`note/note.pdf`](note/note.pdf) (source `note/note.tex`).

**Reported upstream:** https://github.com/JanPastorek/AutoGraphForge/issues/12 (opened 2026-12-01 04:37 UTC).

**Priority.** No earlier refutation was found in the sources listed in [`SEARCH_LOG.md`](SEARCH_LOG.md); the search was not exhaustive.

## Reproduce
Python 3.10+, standard library only. The census needs nauty's `geng` on PATH (`brew install nauty` or `apt install nauty`);
without it the census step is skipped.

```
python3 verify/verify_triameter.py
```

Expected tail of the output (also in `verify/python_output.txt`):

```
census n=14: 509 connected cubic graphs, 1 violate the bound ['M??E@_Kof?EGF?BG?']
census total connected cubic graphs, n<=14: 621
```

## How to cite
Yang, R. (2026). *A cubic graph exceeds the proposed triameter bound.* Zenodo. https://doi.org/10.5281/zenodo.24706266

## AI disclosure
The construction and proof were developed with the assistance of ChatGPT. The verification program and census code were written by Claude (Anthropic). The author reviewed the argument, reproduced the computations independently, and takes responsibility for the content.

## Licenses
Note: CC BY 4.0 (`LICENSE`). Code: MIT (`LICENSE-CODE`).
