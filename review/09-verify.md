# Chapter 09 (Transforms: Laplace + Fourier series) -- blind verification

- File: `chapters/09-transforms.tex`
- Questions checked: **67**
- Agreeing with key on first pass: **67 / 67**
- Method: stems/options extracted without key (`build/verify/09-questions.txt`, extractor
  `build/verify/extract09.py`); all 67 solved independently (`build/verify/09-mine.txt`);
  computable items rechecked with sympy (Q5, 10, 17, 20, 31, 32, 43, 48, 53, 54, 58, 60, 64);
  diffed against `\ans` with `build/verify/09-diff.py`.

## Mismatches / defects

| Q | Key before | Mine | Verdict | Fix |
|---|---|---|---|---|
| -- | -- | -- | None found | -- |

Also checked each item for a second defensible option (none found; for example Q35(c) and Q67(c)
are correctly ruled out). Read every solution against its key: the working matches the key in all
67, and the distractor explanations are accurate (e.g. Q32(b) = the $x'(0)=0$ result, Q43(c)
satisfies the ODE but not $y'(0)=0$, Q64 (a)/(b) = 34/43).

## Theory errors

None found. Checked: Laplace table, theorems table (both second-shift forms, $\int_0^\infty f/t$),
worked examples (square-wave $\frac1s\tanh\frac s2$, $y''+4y'+4y=e^{-t}$ with $y'(0)=-1$),
inverse toolkit (log/arctan inverses, $(s^2+a^2)^{-2}$ pairs), Fourier standard series, famous
sums, half-range coefficient table ($x$, $x^2$ cosine/sine, $\sin x$ cosine, $\cos x$ sine), Parseval
forms, complex coefficients ($e^x$: $c_n=\frac{(-1)^n\sinh\pi}{\pi(1-in)}$).

## Unsure / left unchanged

- No changes made. Some items say they have "rebuilt" options or "reconstructed" initial
  conditions (Q3, 4, 11, 13, 14, 31, 32, 33). Each is consistent as written; provenance was not
  re-checked against the source scans.

## Results

- `python3 tools/check.py chapters/09-transforms.tex` -> PASS (67 questions)
- `tools/build_one.sh chapters/09-transforms.tex 9` -> OK (21 pages, 0 big overfull boxes)
