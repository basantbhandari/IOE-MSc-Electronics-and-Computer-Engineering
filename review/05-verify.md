# Chapter 05 (Vector Analysis) - blind verification

- File: `chapters/05-vector.tex`
- Questions checked: 64 (stems/options extracted to `build/verify/05-questions.txt`; my answers in `build/verify/05-mine.txt`; diff script `build/verify/05-diff.py`)
- Agreement on first pass: **64 / 64**. No key changes.

## Mismatches / defects

| Q | Key before | My answer | Verdict | Fix applied |
|---|---|---|---|---|
| 23 | b | b | Solution mislabels distractors ("third option" = b' is actually (d); "last" wrong normalisation is actually (c)) | \sol text relabelled |
| 25 | a | a | Solution mislabels distractors (negative is (c), scalar product is (b), not "first"/"last") | \sol text relabelled; note on (d) added |
| 26 | a | a | Solution says "the first forgets the division by 2"; that is option (d) | \sol text relabelled |
| 59 | c | c | Solution's distractor explanation wrong: $\partial_y(-y^2)=+2y$ gives 7/2, not 5/2 | Rewritten: dropping the $-2y$ term gives 5/2; only $4z$ gives 2 |

## Theory errors fixed
- Divergence/curl tip box: "$\nabla\times(\nabla\cdot)$ is 0" contradicted the next sentence (calling it meaningless). Changed to "$\nabla\cdot(\nabla\times\vec F)$ or $\nabla\times(\nabla\phi)$ is 0".

All other formula/theory boxes checked (BAC-CAB, both four-vector cross product forms, reciprocal system table, position-vector results, spherical/cylindrical divergence, Green/Stokes/Gauss forms, astroid area, $\iiint r^2dV$); no errors found.

## Left unchanged (for parent to decide)
- Q4: keys "Electric current" as scalar, treating "area of a plane surface" as a vector (area vector). This is the standard textbook convention and matches the theory section; some readers might regard area as scalar. Kept.
- Q22: stem's last term is $(\vec c+\vec a)\cdot\vec a'$ (probably $\vec c'$ in intent), kept as printed in the mock; answer is 3 either way, so unambiguous.
- Q63: option (b) $4\pi a^2$ uses an undefined $a$; harmless distractor.

## Checks
- `python3 tools/check.py chapters/05-vector.tex` -> PASS (64 questions)
- `tools/build_one.sh chapters/05-vector.tex 5` -> OK, 18 pages, 0 big overfull boxes
