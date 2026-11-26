# Chapter 7 writer report: Elementary Statistics and Probability

File: `chapters/07-stats-prob.tex` (generated from `build/parts/07/theory.tex` + `build/parts/07/qs.py` via `python3 build/parts/07/gen.py`; edit the parts and regenerate).

## Done criteria
```
PASS chapters/07-stats-prob.tex  (55 questions)
OK 07-stats-prob.pdf  pages=14  big-overfull-boxes=0
```
Target was 40; 55 written.

## Question counts by tag
| Tag | Count |
|---|---|
| Model (BEA 2074, `m2_promod_bea2074`) | 2 (Q38, Q40) |
| External (GATE CS/IT/DA via GATE Overflow) | 9 |
| Practice (original) | 44 |
| Past | 0 |

Answer letters: a 14, b 14, c 14, d 13; no run longer than 2.

## Subtopics (one section each)
1. Descriptive statistics: averages, dispersion, skewness/moments (13 Qs)
2. Correlation and regression (8 Qs)
3. Probability rules, conditional, Bayes (13 Qs)
4. Random variables and expectation (7 Qs)
5. Standard distributions: binomial, Poisson, geometric, uniform, exponential, normal (14 Qs)

## Research items
All 11 in-scope statistics/probability items from `research/math-2.md` are included (BEA Q38, Q40; GATE items 51–59). None were left out.
- BEA Q40: source option (d) was also arguably false. It was reworded to a true statement so the item has one answer, and the solution says so. Key (a) is unchanged.
- GATE CS 1989 Q3-vii was a multi-select "which are FALSE" item. It was recast as "which is TRUE", and the solution notes this.
- The GATE numerical-answer items (2021 SD, 2017 Poisson, 2014 stick) were converted to 4-option MCQs.
- The GATE IT 2007 and 2008 Q27/Q29 keys from the research file were re-derived and confirmed.

## Verification
I checked every numeric key with sympy/scipy/numpy (`build/parts/07/verify.py`). The generator places the correct option by construction.

## Concerns
- Difficulty is weighted towards easy and medium items. The roughly 10 hard items are the corrected-SD, regression-r, Bayes medical-test, two-consecutive-evens, Poisson 1/3/5 and the two-normal item.
- No new bib entries. No macros added.
