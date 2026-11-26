# Chapter 08 (Elementary Trigonometry and Logarithm) - blind verification

- File: `chapters/08-trig-log.tex`
- N checked: **58**
- Agreeing with the key on the first pass: **58 / 58** (no key changes)
- Method: I extracted stems and options with no key or solutions (`build/verify/08-questions.txt`) and solved every question by hand
  (`build/verify/08-mine.txt`). I checked the computable items numerically in `build/verify/08-check.py`, then diffed them against
  `\ans` with `build/verify/08-diff.py`.
- General-solution questions (Q17, 18, 19, 21, 23, 24): for each option family I built the set of roots in [0,2pi) for n = -12..12
  and compared it with sympy `solveset` on [0,2pi). Exactly one option matched in every case, and it was the keyed option:
  Q17 c, Q18 b, Q19 d, Q21 d, Q23 c, Q24 a. No second answer that is a subset or superset of the true root set was correct.
  Q23 (a) is a strict superset (it adds pi/6, which is not a root). Q23 (d) is a subset (it misses 0). Q18 (c) and
  Q19 (a) are also subset or superset traps, and both are correctly wrong.
- Numeric checks: Q8, 14, 16, 20 (4 roots), 25 (=1 for several x>0), 34 (x=-1 extraneous), 42, 43, 48, 49, 54 (20 digits) and 58.
  All agree with the key.
- Answer-letter spread: a 15, b 14, c 14, d 15.

## Mismatches / defects

| Q | Key before | Mine | Verdict | Fix applied |
|---|---|---|---|---|
| none | - | - | All 58 keys correct | - |

## Text fixes (no change to answers)

| Location | Issue | Fix |
|---|---|---|
| Sol 40 | Quote not closed: ``necessarily option | ``necessarily'' option |
| Sol 58 | "The first distractor is the reciprocal" was unclear, because option (a) is the correct answer | "Option (b) is the reciprocal" |
| Inverse-trig formula box | `tan^-1 x - tan^-1 y = tan^-1((x-y)/(1+xy))` was stated with no condition | Added the condition (xy > -1) |

## Theory review
I re-derived or spot-checked the standard-values table, allied angles, the identity and sum-to-product boxes,
the conditional identities, the general-solution table, the inverse-trig ranges and identities,
the triangle formulas (r, R, half-angle, ambiguous case, heights) and the log laws. Worked Examples 3-5, 8, 9, 11 and 12
are correct. Apart from the missing tan^-1 difference condition above, I found no errors.

## Unsure / left unchanged
- Q5 option (b) pi is a period but not the fundamental one. The stem says "fundamental", so only (a) is correct. I left it as is.
- Provenance: 4 `\tagmodel{m2_promod_bea2074}` items (Q1, 17, 25, 45) match the intro's description of the BEA 2074 paper.
  Q25 adds the condition x>0, and the solution says so. I did not check these against the source.

## Checks
- `python3 tools/check.py chapters/08-trig-log.tex` -> PASS (58 questions)
- `tools/build_one.sh chapters/08-trig-log.tex 8` -> OK (15 pages, 0 big overfull boxes)
