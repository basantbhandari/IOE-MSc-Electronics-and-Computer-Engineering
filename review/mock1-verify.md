# Mock Test 1 — blind verification and de-duplication

File: `mocks/mock1.tex` (100 MCQs). Questions-only extract: `build/verify/mock1-questions.txt`;
my blind answers: `build/verify/mock1-mine.txt`; scripts: `build/verify/mock1-{extract,calc,cpp,diff,dups,repl,edit}.py`.

## 1. Blind verification
- 100 checked; **100/100 agree** with the key on first pass (diff by `mock1-diff.py`).
- Computed checks (`mock1-calc.py`): CRC Q77 = 111, Q35 = π/4, Q49, Q52 12.8 kW, Q57 7.96 kHz,
  Q62 1.59 kHz, Q73 4.81, Q83 49.9 dB, Q84 29.9 kbps, Q60 0.483, Q96 2^10, Q100 MST = 10 (brute force),
  Q98 recurrence, Q44 roots 7π/6, 11π/6, Q31 Euler identity.
- All 6 C++ snippets (Q86–89, 91, 92) compiled with clang++ -std=c++17 and run: outputs
  `AB-ba`, `Df Bg `, `52`, `ITTT`, `1D3`, `CCC!` — all match the key.
- Solutions section read in full: working agrees with the key throughout; distractor explanations
  checked numerically (e.g. Q57 15.9 kHz ↔ Vp=5, Q84 14.9 kbps ↔ SNR=30, Q61 5.6 V ↔ ignoring VBE).
- **Defects found: none.** No second defensible option found. (Q9 "Thermostat : Temperature"
  is a deliberate near-miss; the solution explains regulate-vs-measure. Left as is.)

## 2. De-duplication (build/verify/mock-dups.json, 13 entries for mock1)

| # | Q | dup_of | Verdict | Reason |
|---|---|---|---|---|
| 0 | 14 | ch04 algebra | REPLACE | identical cubic and question (Σα²) |
| 1 | 17 | ch04 algebra | KEEP | ENGINEER vs LETTER: different word and answer, must re-solve |
| 2 | 20 | ch04 algebra | REPLACE | identical inequality |2x−3|<5 |
| 3 | 22 | ch05 vector | REPLACE | same vector a, b differs by one sign; near-copy of the chapter item |
| 4 | 23 | ch05 vector | REPLACE | identical parallelepiped edges |
| 5 | 28 | ch06 calculus | KEEP | 1−cos4x vs 1−cos2x: different answer (8 vs 2), standard template |
| 6 | 30 | ch06 calculus | REPLACE | identical (x^x at x=e) |
| 7 | 33 | ch06 calculus | REPLACE | identical (LMVT for x³ on [0,3]) |
| 8 | 34 | ch06 calculus | REPLACE | identical integrand, overlapping options |
| 9 | 42 | ch07 stats | REPLACE | identical Poisson P(1)=P(2) question |
| 10 | 43 | ch08 trig | REPLACE | same triangle 3,5,7 with sides relabelled, same answer 120° |
| 11 | 48 | ch09 transforms | KEEP | 1/(s(s+1)) vs 1/(s(s+2)): different answer, template only |
| 12 | 96 | ch16 discrete | KEEP | 4 vs 3 elements: different answer (2^10 vs 2^6), must re-solve |

Within-mock duplicates: none found. Not flagged but noted: Q21 (maximise 3x+2y, x+y≤4, x+3y≤6)
shares constraint numbers with a ch04 *minimise* item (≥ constraints, answer 8) — different
region and answer, KEPT. (mocks/mock2.tex contains an exact copy of Q21 and of the old Q23;
that is mock2's verifier's concern since mock1 is earlier.)

## 3. Replacements (key letters unchanged)

| Q | Topic | Letter | New question | Verified by |
|---|---|---|---|---|
| 14 | Algebra (theory of equations) | a | Σ1/α for x³−4x²+x+6=0 → −1/6 | sympy roots (−1,2,3) |
| 20 | Algebra (inequalities) | c | \|3x+2\|≥7 → x≤−3 or x≥5/3 | sympy solve_univariate_inequality |
| 22 | Vector (projection) | a | proj of 3i−j+2k on 2i+j−2k → 1/3 | sympy dot/norm |
| 23 | Vector (box product/coplanarity) | d | 2i−j+k, i+2j−3k, 3i+λj+5k coplanar → λ=−4 | sympy det |
| 30 | Calculus (parametric derivative) | b | cycloid slope at t=π/3 → √3 | sympy |
| 33 | Calculus (Rolle) | b | e^x sin x on [0,π] → c=3π/4 | sympy solveset on (0,π) |
| 34 | Calculus (integration) | a | ∫dx/√(5+4x−x²) → sin⁻¹((x−2)/3)+C | sympy derivative check; distractors checked non-equal |
| 42 | Statistics (binomial) | b | mean 6, var 4 → n=18 | sympy solve (mean 4/var 3 avoided: exists in ch07) |
| 43 | Trigonometry (sine rule) | c | A=45°, B=60°, a=√2 → b=√3 | sympy |

Each replacement has a fresh \sol with key step and distractor reasoning. Key expressions grepped
in chapters/ and mocks/: no matches. Composition unchanged (same topic block for each).

## 4. Final state
- Letter distribution (script `mock1-diff.py`): a 24, b 26, c 25, d 25; longest run 2.
- `python3 tools/check.py mocks/mock1.tex` → PASS (100 questions).
- `tools/build_one.sh mocks/mock1.tex 17` → OK, 18 pages, 0 big overfull boxes.
- `build/parts/mock1/STALE.txt` written (generator sources are now stale).
