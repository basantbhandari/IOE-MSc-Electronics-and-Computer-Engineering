# Chapter 06 (Calculus) - blind verification

- File: `chapters/06-calculus.tex`
- Questions checked: **111**
- Agreeing with key on first pass: **111 / 111** (0 key mismatches)
- Method: solved every question from `build/verify/06-questions.txt` (stems + options only);
  answers in `build/verify/06-mine.txt`. Computable items (limits Q1/4/5/9/11, Q23, Q35, Q64-66,
  Q69/70/72/73/75, Q84, Q88, Q99/104/106/108) confirmed with sympy/scipy
  (`~/.hermes/cache/scratch/verify-06/check.py`), which also diffed the answers against `\ans`.

## Mismatches / defects

| Q | Key before | Mine | Verdict | Fix applied |
|---|-----------|------|---------|-------------|
| 18 | a | a | Key correct; solution's distractor note was wrong (it said $e^e\cdot e$ comes from the power rule $x\cdot x^{x-1}$, but that term equals $x^x=e^e$) | Rewrote the distractor sentence in `\sol{18}` |

No key changes. Checked all items for a second defensible option, and found none.
Includes subset/"which is not" items Q14, Q34, Q41, Q63, Q77, Q108.

## Theory boxes
Read all formula, tip, trap and example boxes (standard limits, Maclaurin series, nth derivatives
and Leibniz recurrence, the Euler-corollary table, Jacobians, curvature, the integral table,
Wallis/Beta/Gamma, ready-answer areas and volumes, first-order ODE recipes and IFs, the PI
table including the $xV$ rule, Cauchy-Euler, Wronskian). Found no factual errors and changed
nothing.

## Unsure / left unchanged
- Q108: options (a) 15 years and (d) 15.8 years are both "about" the true 15.85. Key (d) is
  clearly the intended answer, and (a) is explained as the linear-growth slip. Left as is.
- Q63: the stem already specifies the Cauchy principal value, so key (a) 0 is sound. Left as is.

## Checks
- `python3 tools/check.py chapters/06-calculus.tex`: PASS (111 questions)
- `tools/build_one.sh chapters/06-calculus.tex 6`: OK (33 pages, 0 big overfull boxes)
