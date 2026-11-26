# Chapter 15 (OOP in C++) — blind verification

- File: `chapters/15-oop-cpp.tex`
- Questions checked: **88**
- Agreeing with key on first pass: **88 / 88**
- Method: solved all from `build/verify/15-questions.txt` (no key/solutions) → `build/verify/15-mine.txt`;
  diffed against `\ans` with a script. All 44 code questions were extracted and compiled/run with
  `clang++ -std=c++17` (script: `~/.hermes/cache/scratch/verify-15/runall.py`). Every run output
  (or compile error, for Q11, 12, 27, 47, 49, 62, 63, 72) matched the keyed option.

## Mismatches / MCQ defects

| Q | Key before | Mine | Verdict | Fix |
|---|---|---|---|---|
| — | — | — | No mismatches; no second-correct-option or none-correct defects found | — |

Solutions read in full; none contradicts its key. Spot checks: Q16 DCDACC, Q35 858, Q36 7 -4,
Q52 AABCD, Q64 D1D2, Q74 112, Q82 MT6, Q83 4 15, Q85 12 60 3 — all clang-confirmed.

## Theory-box checks

Compiled the worked examples (`theory.cpp` in scratch): DCDAC, `3 2`, `Base Der`, SGG, 6+7i,
L4L, B7D — all match the text.

Fix applied (wording only):
- File-handling example (HELLOWORLD): "Printing `c << tellg() << c` shows L4L" read as one
  expression evaluated at the end, which would print `L9L`. Reworded to say it is the first `c`,
  the `tellg()` taken right after it, then the second `c`.

## Left unchanged (for the parent to decide)
- Q49 option (a) says "`f` is private in `D`"; clang's message is "'f' is a private member of 'B'".
  Under private inheritance `f` does become private in `D`, so the option is correct. No change made.
- Intro claim that virtual functions and inheritance are "the most frequently asked themes" in
  Nepali exams is not checked against any source.

## Checks
- `python3 tools/check.py chapters/15-oop-cpp.tex` → PASS (88 questions)
- `tools/build_one.sh chapters/15-oop-cpp.tex 15` → OK (31 pages, 0 big overfull boxes)
