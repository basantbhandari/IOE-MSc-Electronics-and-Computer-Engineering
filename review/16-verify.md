# Chapter 16 (Discrete Structure) — blind verification

- File: `chapters/16-discrete.tex`
- Questions checked: **91** (from `build/verify/16-questions.txt`, stems + options only)
- My answers: `build/verify/16-mine.txt`; diff script `build/verify/16-diff.py`
- Agreement on first pass: **91 / 91**. No key changes.

Computed/traced items included: truth tables (Q3, Q4, Q8, Q10), quantifier
equivalences (Q5), pigeonhole (Q15), relation/function counts (Q20, Q23–Q27, Q29–Q31),
lattice check of the N5 poset (Q22), minimal DFA sizes (Q42 unary 3a+5b → 9, Q44, Q45),
DFA trace (Q43), recurrences (Q55 → 97, Q57 → 21, Q59), Euler/planarity (Q62–Q64, Q87),
Dijkstra traces (Q79 → SACET with strict-improvement rule; Q81 on graph H → F,E,D,B,C,A),
Euler path on H (Q80, odd vertices B, E), tree counts (Q83, Q84), Havel–Hakimi (Q91).

## Mismatches / defects

| Q | Key before | Mine | Verdict | Fix |
|---|---|---|---|---|
| — | — | — | No answer mismatches | — |
| Sol 10 | b | b | Solution wording defect: called option (b) "the first" and (a),(c) "the second and third" | Reworded to "option (b) … Options (a) and (c) are tautologies" |

## Theory errors fixed

- Methods-of-proof table (Existence row): example "there is an irrational $a^b$ that is
  rational" was self-contradictory → "there are irrational $a,b$ with $a^b$ rational".

Other theory checked and found correct: equivalence/quantifier boxes, relation/function
counting box, machine tuples, minimal-DFA table, end-01 and mod-3 DFA figures, recurrence
examples (a_3=46, particular solution −2^{n+1}), Kruskal (13) and Dijkstra-from-A (13) on H.

## Unsure / left unchanged

- None of consequence. Q38 (Mealy/Moore as 6-tuple) and Q51 (TM 7-tuple) follow the
  common textbook conventions; some texts count differently, but options are unambiguous.

## Checks

- `python3 tools/check.py chapters/16-discrete.tex` → PASS (91 questions)
- `tools/build_one.sh chapters/16-discrete.tex 16` → OK (23 pages, 0 big overfull boxes)
