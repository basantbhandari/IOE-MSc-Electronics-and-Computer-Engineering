# Chapter 07 (Elementary Statistics and Probability) - blind verification

- File: `chapters/07-stats-prob.tex`
- Questions checked: **55**
- Agreeing with key on first pass: **55 / 55**
- Method: extracted stems/options only (`build/verify/07-questions.txt`, via `build/verify/extract07.py`),
  solved independently (`build/verify/07-mine.txt`), numeric checks in `build/verify/07-calc.py`
  (Q2, Q12, Q29, Q34, Q42, Q44, Q50-52), diffed with `build/verify/07-diff.py`.

## Mismatches / defects

| Q | Key before | Mine | Verdict | Fix |
|---|---|---|---|---|
| - | - | - | No mismatches | none |

All 55 solutions were read; none contradict the key. Distractor explanations checked (e.g. Q21 21.07 = 20 + b_xy*2,
Q44 6905.6 e^{-15} = 1.0249e6 e^{-20}, Q52 exact binomial 0.4046).

## Theory errors fixed

None found. Formula boxes (averages, dispersion, skewness/kurtosis, regression, probability rules,
expectation, distribution table, z-table) were checked and are correct.

## Left unchanged - for parent to decide

- **Q2** (variance of 2,4,6,8,10) and **Q12** (variance of first 10 naturals): both offer the
  population value (key: 8, 8.25) *and* the sample/(n-1) value (10, 9.17). The chapter explicitly
  states the convention "divide by n unless sample/unbiased is stated" (trapbox, formula box) and
  the solutions explain the n-1 distractor, so the keys are consistent with the book. If strict
  single-answer wording is wanted, change the stems to "population variance" (no key change).

## Checks

- `python3 tools/check.py chapters/07-stats-prob.tex` -> PASS (55 questions)
- `tools/build_one.sh chapters/07-stats-prob.tex 7` -> OK, 14 pages, 0 big overfull boxes
- No changes made to the chapter file. Not committed.
