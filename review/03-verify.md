# Chapter 03 (Basic Mathematics) — blind verification

- File: `chapters/03-math-basic.tex`
- Questions checked: **72**
- First-pass agreement with key: **72 / 72**
- I solved every item by hand from `build/verify/03-questions.txt`, which has no key and was confirmed to match the current chapter stems. Answers are in `build/verify/03-mine.txt`, and `build/verify/03-diff.py` compares them with the key.
- I also recomputed these with sympy (`build/verify/03-check.py`): Q20, 24, 27, 31, 36, 37, 38, 39, 44, 46, 55, 60, 61, 62, 63, 65, 68. All results match the key.

## Mismatches / defects

| Q | Key before | Mine | Verdict | Fix |
|---|-----------|------|---------|-----|
| — | — | — | No key mismatches | — |
| 4 (solution only) | a | a | The solution's explanation of distractor 50 was wrong ("subtracts the intersection only once") | Reworded: 50 = 90 − 2(20), i.e. it subtracts 2n(C∩P) from the union instead of from n(C)+n(P) |

## Second-correct-option / ambiguity scan
- No question has two defensible options.
- Q11: whether ℕ starts at 0 or 1 does not change the answer, since option (c) is non-empty either way.
- Q38: −30° also removes the xy-term, but +30° does not, so (a) is still wrong.

## Theory boxes
I checked the set-algebra and counting rules, function counts/inverse/range/period formulas, line and pair-of-lines formulas, circle conditions, the conic table, the conjugate-hyperbola relation, direction cosines and cube facts, plane/line/sphere formulas, and all worked examples. I found no errors.

## Left unchanged / for parent
- None.

## Checks
- `python3 tools/check.py chapters/03-math-basic.tex` → PASS (72 questions)
- `tools/build_one.sh chapters/03-math-basic.tex 3` → OK (18 pages, 0 big overfull boxes)
