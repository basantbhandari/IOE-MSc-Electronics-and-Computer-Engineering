# Mock Test 3: writer report

File: `mocks/mock3.tex` (built as chapter 19). Parts, scripts and data are in `build/parts/mock3/`.

## Done criteria
- `python3 tools/check.py mocks/mock3.tex` gives `PASS mocks/mock3.tex  (100 questions)`
- `tools/build_one.sh mocks/mock3.tex 19` gives `OK mock3.pdf  pages=19  big-overfull-boxes=0`, with no Overfull warnings left in the log.

## Per-topic counts (from `stats.py` over `topics.txt`, which match the composition)
| Topic | Count | Qs |
|---|---|---|
| English: TC/SE | 2 | 1-2 |
| English: Reading (Passage A history of technology: 1858/1866 Atlantic cable; Passage B public health/statistics: screening and base-rate neglect) | 4 | 3-6 |
| English: Error spotting | 2 | 7-8 |
| English: Analogies | 2 | 9-10 |
| Math: Basic (sets/functions, 2D conic, 3D planes) | 3 | 11-13 |
| Math: Algebra (polynomial, complex, P&C, equations, matrices/adjoint, eigen/diagonalizability, series, LP) | 8 | 14-21 |
| Math: Vector (triple product, reciprocal system, directional derivative, solenoidal field, Green, Gauss) | 6 | 22-27 |
| Math: Calculus (limits x3, continuity/differentiability, Euler's theorem, parametric derivative, extrema, indefinite/definite/improper integrals, area, linear ODE, 2nd-order ODE) | 12 | 28-39 |
| Math: Statistics & probability | 3 | 40-42 |
| Math: Trigonometry & logarithm | 4 | 43-46 |
| Math: Transforms (2 Fourier, 2 Laplace) | 4 | 47-50 |
| EC: Electrical circuits (MPT, 3-phase, resonance, transient, two-port) | 5 | 51-55 |
| EC: Electronics circuits (op-amp saturation, MOSFET model, CMRR, Zener, rectifier ripple, Wien oscillator, DAC, INA, boost SMPS, tuned amp) | 10 | 56-65 |
| EC: Computer architecture & digital logic | 10 | 66-75 |
| EC: Computer networks | 5 | 76-80 |
| EC: Communication systems | 4 | 81-84 |
| EC: OOP in C++ (virtual/non-virtual, ctor/dtor order, virtual call in ctor, operator++, static, templates, protected inheritance, file modes) | 8 | 85-92 |
| EC: Discrete structure | 8 | 93-100 |

## Letter distribution
a 25, b 27, c 24, d 24. The longest run of one letter is 2.

## Difficulty split (target 25/45/30)
Easy 25, Medium 45, Hard 30 (per-question labels are in `key.txt`).

## Flavour
- "Which statement is FALSE" is used 3 times: Q4, Q19 and Q55.
- Boundary and conceptual traps include Q8 (no-error item), Q11 (domain endpoint), Q14 (negative sum of squares), Q17 (infinitely many solutions), Q21 (degenerate LP optimum), Q29, Q36 (improper integral), Q46 (ambiguous case), Q49 (Dirichlet), Q50 (final value theorem not applicable), Q56 (saturation), Q57 (triode, not saturation), Q59 (Zener off), Q66 (overflow), Q79 (GBN vs SR), Q87 (virtual call in a constructor) and Q90 (template vs promotion).

## Verification
- Every computable answer was checked in `verify.py`, `verify2.py` and `verify3.py` (sympy, brute force, ipaddress, CRC, Kruskal, Myhill-Nerode class count, Tahoe simulation).
- The C++ items (Q85-Q90, Q92) were compiled and run (`q.cpp`); the outputs were Db, AMCcma, BD, "12 1", 32, ITTT, E.
- Q91's access rule was confirmed by a clang compile error (`q91.cpp`).
- `assemble.py` checks that the first letter of every solution matches the key: no mismatches.

## Concerns
- Q80 (TCP Tahoe) depends on a convention: cwnd switches to linear growth when it equals ssthresh, and the post-timeout cwnd is capped at the new ssthresh. The stem states this explicitly, and the item was redesigned so that both common capping conventions give 9.
- Q56 assumes a rail-to-rail output, as stated in the stem.
- Q2 (sentence equivalence) and Q9/Q10 (analogies) are judgement items. Their distractors were chosen to be clearly wrong in meaning or relation.
