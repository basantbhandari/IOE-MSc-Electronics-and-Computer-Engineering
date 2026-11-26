# Chapter 6 (Calculus) — writer report

## Final checks
```
$ python3 tools/check.py chapters/06-calculus.tex
PASS chapters/06-calculus.tex  (111 questions)
$ tools/build_one.sh chapters/06-calculus.tex 6
OK 06-calculus.pdf  pages=33  big-overfull-boxes=0
```
The only overfull boxes (all under 26pt) are in the printed bibliography (long URLs). None are in the chapter body.

## Resume
I kept the interrupted writer's theory (`build/parts/06/theory1.tex` and `theory2.tex`) unchanged. It covers all 8 sections and 21 worked examples. I spot-checked its formulas with sympy (Leibniz recurrence, astroid/cardioid/paraboloid results, Wallis values, worked-example answers); all were correct.

I added the questions, answer key and solutions, then assembled the chapter.
- **Generator:** `build/parts/06/gen.py` (`verify` / `build`).
- **Question data:** `build/parts/06/qb1..qb8_*.py`, one file per subtopic.
- **How answers are checked:** every question carries a sympy check expression. `gen.py build` refuses to write the chapter unless all checks pass. Five conceptual items (order/degree, Bernoulli substitution, curve family, impulse response) have trivial checks and were reasoned by hand.
- **How the key is built:** answer letters are generated from the data, so the key cannot drift from the questions.

## Question counts (111; target 80)
| Tag | Count |
|---|---|
| `\tagmodel` (BEA 2074 coaching model) | 12 |
| `\tagext` GATE (EC/CS/DA) | 21 |
| `\tagext` IOE B.E. EM-II semester papers | 2 |
| `\tagpractice` | 76 |
| `\tagpast` | 0 |

- **By subtopic:** limits/continuity 15, ordinary differentiation 11, partial differentiation 10, applications of derivatives 16, indefinite integration 10, definite/improper/multiple integration 19, applications of integration 9, ODE 21.
- **Answer letters:** a 27, b 28, c 28, d 28. The longest run is 2.

## Research items: fixes and omissions
I used every calculus/ODE item from `research/math-2.md` (items 10–21, 24–44, 60, 62) except the one below. I made these fixes, and each one is noted in its solution:
- **BEA Q36** ($\int\sin^4\cos^4$): the source key 2/35 is wrong, and no printed option was correct. The correct value is 3π/256. I replaced options (c) and (d).
- **BEA Q33:** I corrected the stem to $xu_x+yu_y$; the printed stem lacked the multipliers.
- **BEA Q32:** I stated in the stem that the integral is a principal value, because the integrand is singular at 0.
- **BEA Q37:** the duplicated option (d) has been replaced.
- **GATE numerical-answer, multiple-select and truncated-option items:** converted to 4-option MCQs (noted in each solution).
- **Omitted: research item 61** (IOE B.E. 2082 Bhadra Euler item). The notes do not give its function. Its result ($\sin 2u$) is already tested by item 62.

## Concern for the parent: shared bib fix
`tools/build_one.sh` failed at first. The cause was the bibliography, not the chapter: `research/math-2.bib` (26 entries) and `research/ec-circuits-electronics-comm.bib` (1 entry) had an unescaped `Q&A` in `howpublished`, which breaks LaTeX. I changed these to `Q\&A` and re-ran `python3 tools/merge_bib.py`. `sources.bib` now has 121 entries. Any other chapter that cites these keys needed this fix too.

No new macros. No new bib entries.
