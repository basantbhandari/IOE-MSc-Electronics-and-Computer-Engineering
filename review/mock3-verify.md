# Mock Test 3: blind verification and de-duplication

## Blind verification
- 100 questions checked. Questions file: `build/verify/mock3-questions.txt` (extracted by
  `build/verify/mock3-extract.py`, which strips the key and solutions). My answers: `build/verify/mock3-mine.txt`.
- First-pass agreement with the key: **100/100** (`build/verify/mock3-diff.py`).
- Computations: `build/verify/mock3-calc.py` (CRC, series, limits, ODE, MST, recurrence, etc.).
  All 8 C++ snippets were compiled with clang++ -std=c++17 and run
  (`~/.hermes/cache/scratch/verify-mock3/q.cpp`); outputs Db, AMCcma, BD, `12 1`, 32, ITTT, E match the key.
  Q91: `b.z` in `main()` fails to compile ("'z' is a protected member"), so (d) is confirmed.
- No solution contradicted its key, and no question had a second defensible option.

| Q | Defect | Fix |
|---|--------|-----|
| 85 | `delete p` through `B*` when `B` has no virtual destructor is undefined behaviour (the printed output is unaffected) | Removed `delete p;` from the snippet. Key (a) and solution unchanged. |

## Duplicate entries (build/verify/mock-dups.json, 17 entries)
| # | Mock Q | dup_of | Verdict | Reason |
|---|--------|--------|---------|--------|
| 0 | 14 | ch04 | KEEP | Different cubic (sum of squares is -2 here, 14 in ch04), so the reader has to re-solve. |
| 1 | 24 | ch05 | KEEP | Different φ, point and direction. |
| 2 | 31 | ch06 | KEEP | Different degree (3 here, 1 in ch06), so the answer differs and the degree must be worked out. |
| 3 | 43 | ch08 | REPLACE | Same equation sin2x=cos x on [0,2π]. |
| 4 | 47 | ch09 | REPLACE | Same question (a_n of x² on (-π,π)). |
| 5 | 49 | ch09 | REPLACE | Same question (x at x=π). |
| 6 | 53 | mock2 | KEEP | Different L and C (15.9 Hz here, 159 Hz in mock2), and the option sets differ. |
| 7 | 60 | ch11 | KEEP | Full-wave with different C and I vs half-wave. |
| 8 | 66 | ch12 | REPLACE | Same operands 01100100+00111100. |
| 9 | 68 | mock1 | REPLACE | Same question (NAND count for XOR). It is also in mock2 and ch12. |
| 10 | 76 | mock2 | REPLACE | .77/26 vs .75/26 is the same subnet with the same answer (.127). |
| 11 | 84 | mock1 | REPLACE | Same Shannon data (3 kHz, 30 dB). |
| 12 | 93 | mock1 | KEEP | Generic stem. The correct options differ: (p→q)∨(q→p) here vs modus ponens in mock1. |
| 13 | 94 | mock1 | REPLACE | Same question with the same option set. It is also in mock2. |
| 14 | 98 | mock2 | REPLACE | Same recurrence and initial values. |
| 15 | 99 | ch16 | KEEP | Different options (concrete graphs vs the GATE property-style ones). |
| 16 | 100 | mock1 | REPLACE | Same graph and weights. It is also in mock2. |

I found no duplicates inside the mock.

## Replacements (each keeps its topic and its key letter)
Each one is checked in `build/verify/mock3-repl.py`, and I grepped chapters/ and mocks/ for its key expression to confirm it is new.

| Q | Topic | Letter | New question | Verification |
|---|-------|--------|--------------|--------------|
| 43 | Trig | c | Number of solutions of tan x+sec x=2cos x in [0,2π] = 2 (3π/2 is extraneous) | solveset plus a check that cos x ≠ 0 |
| 47 | Transforms (Fourier) | a | b_n of x² on (0,2π) = -4π/n | sympy integral (a_n = 4/n²) |
| 49 | Transforms (Fourier) | b | f=0 on (-π,0), x+1 on (0,π): series at x=π → (π+1)/2 | partial sum with 4000 terms = 2.07072 |
| 66 | Comp arch | d | 10011100+11000100 (−100 + −60) → 01100000 with overflow | 8-bit arithmetic |
| 68 | Digital logic | b | Minimum number of 2-input NAND gates for AB+CD = 3 | brute-force search over NAND circuits: no circuit with 2 gates or fewer works, one with 3 does |
| 76 | Networks | b | 10.45.170.9/20 → 10.45.160.0, 4094 usable hosts | Python ipaddress |
| 84 | Comm | b | 36 kbps over a noiseless 3 kHz channel → 64 levels (Nyquist) | 2^(36000/6000) |
| 94 | Discrete (logic) | a | ¬∀x(S→P) ≡ ∃x(S∧¬P) | truth-table check of all 4 options on domains of size 1 to 3 |
| 98 | Discrete (recurrence) | a | a_n=4a_{n-1}-4a_{n-2}, a0=1, a1=4 → a5=192 | iteration agrees with (n+1)2^n |
| 100 | Discrete (graphs) | b | New 5-vertex graph, MST weight 15 | brute force over all 4-edge spanning trees |

Each replacement has a fresh \sol that explains the trap. The original file is kept at `build/verify/mock3-orig.tex`, and the edits are applied by `build/verify/mock3-apply.py`.
`build/parts/mock3/STALE.txt` has been written.

## Final state
- `python3 tools/check.py mocks/mock3.tex`: PASS (100 questions).
- `tools/build_one.sh mocks/mock3.tex 19`: OK (19 pages, 0 big overfull boxes).
- Letter distribution (counted by script): a 25, b 27, c 24, d 24. The longest run is 2.
