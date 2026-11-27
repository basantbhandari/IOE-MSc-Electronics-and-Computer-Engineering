# Mock Test 4: blind verification and de-duplication

## Blind verification
- 100 questions checked. Questions file: `build/verify/mock4-questions.txt` (key and solutions stripped). Answers: `build/verify/mock4-mine.txt`. Both were written by the first (interrupted) verifier pass. This pass resumed from them and did not re-solve from scratch.
- Agreement with the original key (`git show HEAD:mocks/mock4.tex`): **100/100** (`build/verify/mock4-status.py`).
- All 7 C++ snippets (Q85–89, Q91, Q92) were compiled with clang++ -std=c++17 and run by `build/verify/mock4-cpp.py` (scratch dir `~/.hermes/cache/scratch/verify-mock4/`). Every output matches the keyed option, including the new Q87 (prints `9`). Q90 (abstract classes) is conceptual: (c) is the only true statement.
- No defects were found in the questions that were kept: no wrong key, no second defensible option, no solution contradicting its key.

## Duplicate entries (build/verify/mock-dups.json, 30 entries)
| # | Mock Q | dup_of | Verdict | Reason |
|---|--------|--------|---------|--------|
| 0 | 18 | ch04 | KEEP | Different cubic: the sum of squares is −1 here and 14 in ch04. |
| 1 | 20 | mock1 | REPLACE | Same constraints (x+y≤4, x+3y≤6); only the objective changed. |
| 2 | 23 | ch05 | REPLACE | The ch05 match alone would be KEEP, but Q23 used mock3 Q24's φ and direction with only the point changed (stem ratio 0.995). |
| 3 | 25 | mock1 | REPLACE | The field x³,y³,z³ through a sphere is already in ch05 and mock3. |
| 4 | 26 | mock2 | REPLACE | y dx − x dy on the same circle: the answer is mock2's with the sign flipped. |
| 5 | 27 | ch05 | KEEP | Different magnitudes. The stem was reworded (parallelogram area) to bring the text ratio below 0.93. |
| 6 | 29 | ch06 | REPLACE | Same limit. |
| 7 | 30 | ch06 | REPLACE | Same question (y=xˣ at x=e). |
| 8 | 31 | ch06 | REPLACE | Same function u. |
| 9 | 33 | ch06 | REPLACE | Same integrand. |
| 10 | 34 | ch06 | KEEP | sin⁶ (even power, has the π/2 factor) vs sin⁵, so the reader has to re-solve. |
| 11 | 35 | ch06 | REPLACE | Same integral. |
| 12 | 36 | ch06 | REPLACE | Same two parabolas. |
| 13 | 44 | ch08 | REPLACE | Same equation sin2x=cos x. |
| 14 | 45 | ch08 | REPLACE | Same sum tan⁻¹1+tan⁻¹2+tan⁻¹3. |
| 15 | 46 | mock1 | REPLACE | Same log equation. |
| 16 | 52 | ch10 | REPLACE | Same RLC values. |
| 17 | 57 | mock1 | REPLACE | Same slew rate and amplitude. |
| 18 | 60 | mock1 | REPLACE | Same Zener data. |
| 19 | 66 | mock1 | REPLACE | Same number (−45). |
| 20 | 68 | ch12 | REPLACE | Same minterm list. |
| 21 | 75 | mock2 | REPLACE | Same page-table data. |
| 22 | 81 | mock2 | REPLACE | Same AM data. |
| 23 | 82 | mock1 | REPLACE | Same Carson data. It is also in mock2. |
| 24 | 84 | mock2 | REPLACE | Same Shannon data (3 kHz, 30 dB). |
| 25 | 93 | mock1 | REPLACE | Generic stem, but the correct option (p→q)∨(q→p) is mock3 Q93's answer. |
| 26 | 94 | mock1 | REPLACE | Same formula. |
| 27 | 96 | mock3 | REPLACE | Same question (reflexive and symmetric, 4 elements). |
| 28 | 98 | mock2 | REPLACE | Same recurrence and initial values. |
| 29 | 100 | mock1 | KEEP | Same edge set but different weights (e.g. AC 3 vs 1, DE 6 vs 2), so the MST must be recomputed. Stem ratio is 0.918. |

## Extra duplicates found by my own scan
The first pass also ran a full scan (`build/verify/mock4-simscan.json`). It found these, and all were REPLACED:
- **Same data as mock3:** Q14 (1+i)^10, also in mock2; Q38 PI of y''−4y'+4y=e^{2x}; Q42 the same regression lines; Q63 the same instrumentation amplifier; Q69 the same MUX inputs; Q72 the same 32 KB/64 B cache; Q87 the same pre/post-increment snippet; Q95 the same "three in the same month" question; Q97 the same "third symbol from the right" DFA.
- **Same data or idea as mock1/mock2:** Q55 (same T-network as mock2); Q58 (same RC phase-shift data as mock2); Q59 (same ripple data as mock2); Q70 (4-bit ripple counter, as in mock1); Q79 (same stop-and-wait data as mock1); Q83 (same PCM data as mock2).
- **Same idea as a chapter:** Q48 (final value through an oscillating s²+4 term, as in ch09); Q49 (x² Fourier coefficient, as in ch09); Q64 (log-amp tenfold change, as in ch11); Q73 (balanced 5-stage pipeline speed-up); Q90 (friend-function property, as in ch15).

## Rewordings (data already differ, stem text ratio was ≥ 0.93)
- Q3 vs ch01: a generic reading-comprehension stem.
- Q15 vs mock2 #19: a different matrix and polynomial.
- Q27 vs ch05: now asks for the parallelogram area.
- Q44 vs ch08: a different equation (sin3x=sin x).

Options and keys are unchanged. The edits are applied by `build/verify/mock4-apply2.py`.

## Inside the mock
`build/verify/mock4-scan.py` finds no pair with stem ratio ≥ 0.90. The pairs flagged earlier test different items, so all are KEEP:
- Q29 (limit) and Q35 (definite integral).
- Q34 (Wallis) and Q35.
- Q85 (constructor/destructor order with an inner scope) and Q91 (virtual-base construction).
- Q87 (operator+ associativity) and Q89 (per-instantiation template statics).

## Replacements (each keeps its topic from build/parts/mock4/topics.txt and its key letter)
Each one is checked in `build/verify/mock4-replacements-verify.py` (44/44 OK). Q87 is checked by `mock4-cpp.py` and Q90 by reasoning. There are 46 replacements in all: 45 are applied by `build/verify/mock4-apply-replacements.py`, and Q23 by `mock4-apply2.py`. I grepped chapters/ and mocks/ for each key expression to confirm it is new.

| Q | Topic | Letter | New question → answer | Verification |
|---|-------|--------|-----------------------|--------------|
| 14 | Algebra | a | (√3+i)^6 → −64 | sympy expand |
| 20 | Algebra | d | max 3x+4y, x+y≤7, 2x+5y≤20 → 23 at (5,2) | grid search |
| 23 | Vector | d | φ=x²z+2y² at (1,1,2) along i+2j+2k → 14/3 | sympy gradient |
| 25 | Vector | b | flux of (x+y², y+z², z+x²) out of cube [0,2]³ → 24 | sympy triple integral |
| 26 | Vector | d | ∮(2x−y)dx+(x+3y)dy on circle r=3 → 18π | direct parametrisation |
| 29 | Calculus | d | lim ((1+x)^{1/x}−e)/x → −e/2 | sympy limit |
| 30 | Calculus | d | (f⁻¹)'(3) for x³+x+1 → 1/4 | sympy |
| 31 | Calculus | a | d(x²y)/dt, x=cos t, y=sin t, at π/4 → −√2/4 | sympy |
| 33 | Calculus | a | ∫dx/(x²−6x+5) → ¼ln\|(x−5)/(x−1)\| | differentiate back |
| 35 | Calculus | c | ∫₀^π x/(1+sin x) → π | numeric quadrature |
| 36 | Calculus | a | area between y=x² and y=x+2 → 9/2 | sympy |
| 38 | Calculus | a | PI of y''+9y=cos3x → (x/6)sin3x | substitution; all 3 distractors fail |
| 42 | Statistics | d | b_yx with σx=3, cov=6 → 2/3 | arithmetic |
| 44 | Trig/log | a | sin3x=sin x on [0,π] → 4 | solveset |
| 45 | Trig/log | b | tan(2tan⁻¹(1/5)−π/4) → −7/17 | 30-digit numeric |
| 46 | Trig/log | b | product of roots of x^{log x}=100x → 10 | substitution |
| 48 | Transforms | d | L⁻¹{e^{−2s}/(s²+1)} → sin(t−2)u(t−2) | sympy inverse Laplace |
| 49 | Transforms | c | \|sin x\|, coefficient of cos2x → −4/(3π) | sympy integral |
| 52 | Circuits | b | RL step, i(τ) → 1.26 A | formula |
| 55 | Circuits | b | T-network A parameter → 1.3 | formula |
| 57 | Electronics | c | emitter-follower R_o with R_s=10k → ≈117 Ω | formula |
| 58 | Electronics | d | Wien bridge 15k/4.7n → 2.26 kHz, gain 3 | formula |
| 59 | Electronics | c | CT full-wave PIV, 12 V rms → 33.9 V | formula |
| 60 | Electronics | c | Zener R_L,min → 400 Ω | formula |
| 63 | Electronics | a | A_c from A_d=200, CMRR 80 dB → 0.02 | formula |
| 64 | Electronics | c | first-order LPF → 1.94 kHz, gain 3 | formula |
| 66 | Comp arch/digital | c | 10110110 (2's complement) → −74 | int arithmetic |
| 68 | Comp arch/digital | b | Σm(4,5,6,7,8,10,12,14) → ĀB+AD̄ | truth tables of all 4 options |
| 69 | Comp arch/digital | b | decoder outputs 1,2,4,7 ORed → A⊕B⊕C | set check |
| 70 | Comp arch/digital | b | mod-12 Johnson → 6 FFs | 2n=12 |
| 72 | Comp arch/digital | b | 2-way 16 KB/32 B → (19,8,5) | computed |
| 73 | Comp arch/digital | c | unbalanced pipeline 3,5,4,6 + latch 1 → 2.57 | computed |
| 75 | Comp arch/digital | b | 64 pages×1 KB, 32 frames → 16 and 15 bits | log2 |
| 79 | Networks | b | window for 100% utilisation, a=4.5 → 10 | 1+2a |
| 81 | Communication | a | SSB-SC saving at m=0.8 → 87.9% | formula |
| 82 | Communication | d | β with k_f=10 kHz/V, A=4, f_m=5 kHz → 8 | arithmetic |
| 83 | Communication | b | PCM 8 kHz×7 bits, Nyquist bandwidth → 28 kHz | arithmetic |
| 84 | Communication | d | SNR for 20 kbps over 4 kHz → 14.9 dB | formula |
| 87 | OOP C++ | d | operator+ with extra +1, a+b+a → 9 | compiled and run |
| 90 | OOP C++ | c | abstract class/pure virtual statement | conceptual |
| 93 | Discrete | a | p→(q→r) ≡ (p∧q)→r | truth table of all 4 options |
| 94 | Discrete | a | ¬∃x∀y(P→Q) ≡ ∀x∃y(P∧¬Q) | 300 random predicates on a domain of 3 |
| 95 | Discrete | b | pairs summing to 21 from 1..20 → 11 | pigeonhole count |
| 96 | Discrete | a | symmetric and antisymmetric relations on a 3-set → 8 | brute force over 2⁹ relations |
| 97 | Discrete | d | min DFA for "contains 101" → 4 | Myhill–Nerode brute force |
| 98 | Discrete | c | a_n=a_{n−1}+6a_{n−2}, a0=0, a1=5 → a4=65 | iteration |

Each replacement has a fresh \sol. `build/parts/mock4/STALE.txt` is present. topics.txt is unchanged (dated before the edits), and the per-topic counts are unchanged.

## Final state
- Similarity scan (`build/verify/mock4-scan.py`) against chapters/*.tex and mocks/mock1–3: the highest stem ratio left is 0.928 (Q18, a different cubic). Other matches of 0.90–0.93 are all KEEP because the data differ: Q13, Q20, Q26, Q38, Q68, Q71, Q100.
- `python3 tools/check.py mocks/mock4.tex`: PASS (100 questions).
- `tools/build_one.sh mocks/mock4.tex 20`: OK (19 pages, 0 big overfull boxes).
- Letter distribution (counted by script): a 25, b 25, c 25, d 25. The longest run is 3.

## Left for parent
- Nothing is committed. Uncommitted: mocks/mock4.tex and review/mock4-verify.md. The build/ directory is gitignored.
- The blind answers in mock4-mine.txt come from the interrupted pass. They agree 100/100 with the original key, but this pass did not re-solve the 54 kept questions independently. It did re-run all C++ snippets.
- Several kept items are close templates of earlier items (stem ratio 0.90–0.93), though their data differ:
  - Q71: 2K×8 chips for 16K×16, vs mock1's 4K×8 for 64K×16.
  - Q100: the same 8-edge graph shape as mock1 Q100, with different weights.
  - Q20: an LP template.

  Replace them if stricter novelty is wanted.
- Q68's new minterm set is fresh, but the stem still matches ch12 #44 at 0.918 because the wording is generic.
