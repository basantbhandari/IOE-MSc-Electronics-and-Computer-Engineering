# Chapter 04 (Algebra) — blind verification

- File: `chapters/04-algebra.tex`
- Questions checked: **94** (questions file regenerated from current source with `build/verify/extract04.py`)
- Agreed with the key on first pass: **94 / 94**. Independent answers are in `build/verify/04-mine.txt`. Computed checks are in `build/verify/04-calc.py`, covering Q3, Q51, Q53, Q65, Q67, Q73, and the key diff.
- Note: the old `04-mine.txt` from an interrupted run had 95 entries and was stale. It was rewritten from scratch.

## Answer key mismatches
None. All 94 `\ans` letters match my independent solutions. I found no second defensible option in any question. I re-checked the likely candidates:
- Q1: `p>0` rules out the root pair 1,1.
- Q75: option (d) fails for eigenvalues {-1,-2,-3}.
- Q89: the region is unbounded, but the minimum still exists.
- Q93: the empty set is convex.

## Defects fixed (typesetting only; no answers changed)
| Q | Key before | Mine | Verdict | Fix |
|---|---|---|---|---|
| 15 | b | b | STEM typo: `Descartes\' rule` puts an acute accent on the "r" (prints "Descartesŕule") | changed to `Descartes' rule` |
| 46 | c | c | STEM typo: `N\'s` puts an accent on the "s" | changed to `N's` |
| 87 | b | b | STEM: unclosed `` `` `` quote | added closing `''` after `$x,y\ge0$` |
| sol 35, 38, 45 | - | - | Solution text: unclosed `` `` `` quotes | closed with `''` |

## Theory boxes
I checked these and found no errors: Vieta, the common-root condition, the remainder tip, the complex toolkit (square root formula, product of the n-th roots of unity), the omega cyclic-shift identities, AGP, telescoping, counting formulas, derangements, the matrix-type table, the determinant box (sign convention of the Vandermonde and circulant formulas), eigen shortcuts, the Cayley-Hamilton example, and the LP example.

## Unsure / left unchanged
- Q15 solution says the negative root is about -2.08. The computed root is about -2.075, so this rounding is acceptable.
- Q41 (necklaces, (n-1)!/2) assumes the necklace can be flipped. This matches the convention stated in the theory box.

## Checks
- `python3 tools/check.py chapters/04-algebra.tex`: PASS (94 questions)
- `tools/build_one.sh chapters/04-algebra.tex 4`: OK, 23 pages, 0 big overfull boxes
