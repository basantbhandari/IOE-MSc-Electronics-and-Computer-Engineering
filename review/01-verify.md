# Chapter 01 verification: English reasoning (chapters/01-english-reasoning.tex)

- Questions checked: **69** (18 TC, 11 SE in pair format, 32 reading across passages A–G, 8 CR)
- Solved blind from the stems and options only (build/verify/01-mine.txt), then diffed against the `\ans` key (build/verify/01-diff.py).
- **First-pass agreement: 69/69.** No mismatches.
- I read every `\sol`. No solution contradicts its key. Every item has exactly one defensible best option. The checks covered SE pairs (fit + match), "far from / anything but / rather than" reversals, EXCEPT logic (Q59) and converse traps (Q66).
- Computable items are correct: Q38 (1500 km round trip at 200 km/ms = 15 ms > 10 ms), Q52 (Dennard scaling gives the same power), Q56 (100 − 40 = 60).
- The passage facts look right: Dig Tsho 1985, Tsho Rolpa lowered 3 m in 2000, Dennard 1974, Jevons 1865.

## Mismatch / defect table

| Q | Key before | Mine | Verdict | Fix |
|---|---|---|---|---|
| — | — | — | No mismatches | — |

## Theory fixes (minor)

| Location | Problem | Fix |
|---|---|---|
| Roots tipbox (`ob-` against) | The example *obdurate* is wrong: its *ob-* is intensive (from *durus*, hard), not "against". | Changed the example to *obstruct, obstinate*. |
| Worked Example 3 | The text said *scathing* "gets the length wrong", but *scathing* says nothing about length. | Changed to "*Exhaustive* is the opposite, *scathing* gets the tone wrong (the line approved)…" |

## Left unchanged (for the parent to decide)

- **Inconsistent mark layout in the intro.** Lines 7–8 quote the syllabus as TC/SE [2×1=2] (two 1-mark items). Lines 10 and 39–45 say English items are "probably about 2 marks each" and that there is "one TC/SE item" of 2 marks. The text does hedge ("prepare for one-mark items as well"), but the two statements disagree.
- **Stray references in the "How to read" bullets.** The examples ("problem: plants follow river", "concession: not openness") and the trapbox example "water spilled from a dam" refer to passages that are not in this chapter. They are harmless but orphaned.
- **Weak items, still single-answer.** Q3 (*premature* is a weak fit, but it is the only negative option). Q32 (the "assumption" is actually stated explicitly in the passage; the solution already admits this).

## Results

- `python3 tools/check.py chapters/01-english-reasoning.tex` → PASS (69 questions)
- `tools/build_one.sh chapters/01-english-reasoning.tex 1` → OK, pages=25, big-overfull-boxes=0
- Not committed.
