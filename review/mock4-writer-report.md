# Mock Test 4: writer report

File: `mocks/mock4.tex` (chapter 20, label `mock:4`). Profile: rank-decider, GATE-style multi-concept items.
Passages: (A) Nepal's seasonal hydropower mismatch and export trade (energy); (B) Duhem/Popper, Neptune vs Vulcan (philosophy of science).

## Done criteria
- `python3 tools/check.py mocks/mock4.tex` gives `PASS mocks/mock4.tex  (100 questions)`
- `tools/build_one.sh mocks/mock4.tex 20` gives `OK mock4.pdf  pages=18  big-overfull-boxes=0` (the log has no overfull boxes at all)

## Per-topic counts (from build/parts/mock4/topics.txt via counts.py)
| Topic | Required | Actual | Match |
|---|---|---|---|
| English TC/SE | 2 | 2 | yes |
| English reading | 4 | 4 | yes |
| English error spotting | 2 | 2 | yes |
| English analogies | 2 | 2 | yes |
| Basic math | 3 | 3 | yes |
| Algebra | 8 | 8 | yes |
| Vector | 6 | 6 | yes |
| Calculus | 12 | 12 | yes |
| Statistics/probability | 3 | 3 | yes |
| Trig/log | 4 | 4 | yes |
| Transforms | 4 | 4 | yes |
| Electrical circuits | 5 | 5 | yes |
| Electronics | 10 | 10 | yes |
| Comp arch/digital | 10 | 10 | yes |
| Networks | 5 | 5 | yes |
| Communication | 4 | 4 | yes |
| OOP C++ | 8 | 8 | yes |
| Discrete | 8 | 8 | yes |

Total 100.

## Letter distribution
a=25, b=25, c=25, d=25. Longest run = 3.
Key: `bacbdaadaddbbabdaabdcddcbdacddacadcabadbadcabbbdcccbddbccdcccaacdccbbbdbcbbaccbcadbdacdaacdbaabadcba`

## Difficulty split
E=20, M=45, H=35 (my own rating, in build/parts/mock4/difficulty.txt).

## Multi-concept items
Laplace with circuits (Q47 RC current, Q48 final value with poles on the jw-axis, Q54 critical damping from the characteristic equation), probability with networks (Q40 Bayes on link loss, Q41 memoryless Poisson arrivals, Q77 binomial slot success), Boolean algebra with discrete counting (Q67 self-dual functions), log with comm/electronics (Q64 log amp, Q84 Shannon with dB), discrete structures with graph algorithms (Q100 Kruskal).

## Verification
- `build/parts/mock4/verify.py`: sympy/scipy checks of every computable item (Q11-Q84, Q95-Q100). FAILS: [] (output in verify.out). One draft value was wrong (Q22 volume: I first had 28, the computation gives 30). The key uses 30.
- C++ items Q85-89, Q91, Q92: compiled with `clang++ -std=c++17 -Wall` and run (`cpp/run_all.sh`). The outputs match the keyed options: ABAaba, `Df Bg Df Bf `, `12 1`, `6 3`, 312, VLRD, `ab12|3`.
- `keycheck.py` confirms that the option at each key letter in the final .tex is the intended correct option (0 mismatches over 100).
- Solutions refer to distractors by value, not by letter, because the options were shuffled to balance letters. Only Q7 and Q8 have a fixed order, because "No error" must stay as (d).

## Workflow / files
build/parts/mock4/: items_*.txt (source of the questions), head.tex, score.tex, gen.py (builds the .tex and balances the letters), verify.py, cpp/, counts.py, keycheck.py, topics.txt, difficulty.txt, key.txt. Rerun with `.venv/bin/python build/parts/mock4/gen.py`.

## Concerns
- Q89 depends on the C++17 left-to-right ordering of `<<` operands. The instructions line says "compile as C++17".
- Q92 writes the file `t.txt` in the working directory. That is harmless, but the program depends on file I/O succeeding.
- Q4 and Q6 (reading inference) are deliberately hard. The supporting lines from the passages are quoted in the solutions.
- The "Object-oriented programming" sub-heading may fall at the bottom of a page, away from Q85 (cosmetic).
- Undefined `\ref{ch:...}` warnings in the score sheet are expected in the standalone build.
