# Mock Test 2: writer report

File: `mocks/mock2.tex` (generated from `build/parts/mock2/{q_eng,q_math,q_ec}.py` by `build/parts/mock2/gen.py`; re-run `.venv/bin/python build/parts/mock2/gen.py` after any edit).
Profile: exam-realistic (30/50/20). Flavour: numerical/computational items with unit traps; Passage A on quantization of neural networks (computing/AI, 250 words), Passage B on carbon tax vs cap-and-trade (economics/environment, 237 words).

## Done criteria
- `python3 tools/check.py mocks/mock2.tex` -> `PASS mocks/mock2.tex  (100 questions)`
- `tools/build_one.sh mocks/mock2.tex 18` -> `OK mock2.pdf  pages=17  big-overfull-boxes=0` (no Overfull warnings at all)

## Per-topic counts (script output from build/parts/mock2/topics.txt; matches the brief exactly)
| Topic | Count | Qs |
|---|---|---|
| English TC/SE | 2 | 1-2 |
| English reading (2 passages x 2) | 4 | 3-6 |
| English error spotting | 2 | 7-8 |
| English analogies | 2 | 9-10 |
| Basic math (sets, 2-D line, 3-D planes) | 3 | 11-13 |
| Algebra (poly, complex, AGP, P&C, det, eigen, LP, inequality) | 8 | 14-21 |
| Vector (projection, box product, dir. derivative, curl/div, Green, Gauss) | 6 | 22-27 |
| Calculus (2 limits, continuity, diff, Euler partial, indefinite, definite, 2 ODE, 3 applications) | 12 | 28-39 |
| Statistics & probability (Bayes, Poisson, regression) | 3 | 40-42 |
| Trig & log (inverse trig, triangle, log eq, digits) | 4 | 43-46 |
| Transforms (Laplace x3, Fourier coeff) | 4 | 47-50 |
| Electrical circuits (MPT, 3-phase, resonance, RC transient, two-port) | 5 | 51-55 |
| Electronics (summer, slew rate, tuned amp, boost, Zener, ripple, phase-shift osc, log amp, flash ADC, IA) | 10 | 56-65 |
| Comp. arch & digital logic | 10 | 66-75 |
| Computer networks | 5 | 76-80 |
| Communication systems | 4 | 81-84 |
| OOP in C++ | 8 | 85-92 |
| Discrete structure | 8 | 93-100 |

## Letter distribution
a 25, b 25, c 25, d 25; longest run 3 (seeded generator enforces it; error-spotting items 7, 8 have fixed letters b, c).

## Difficulty split (build/parts/mock2/difficulty.txt)
Easy 30, Medium 50, Hard 20.

## Verification
- Every computable key checked in `build/parts/mock2/verify.py` (sympy/numpy): all 100 keyed options matched (`audit.py` prints keyed option vs intended correct option: 0 mismatches).
- All six C++ output snippets compiled and run with `clang++ -std=c++17` (`cpp_all.cpp`): `AB|ba`, `Db`, `5 16`, `6`, `7 2.5 a`, `122`.
- All questions are new and tagged `\tagpractice`; no chapter question numbers/wording reused.

## Concerns
- Q73 (cache) depends on the hierarchical-access model; the stem states it explicitly to rule out 19 ns.
- Q8 tests the mandative subjunctive (`insisted that ... submit`); correct in formal/US usage, but some Indian/Nepali coaching material accepts `submits`/`should submit`. The solution explains the rule.
- Q2 is a sentence-equivalence item written in single-answer (pair) format, matching chapter 1's convention.
- Undefined `\ref{ch:...}` in the score sheet are expected in the standalone build.
