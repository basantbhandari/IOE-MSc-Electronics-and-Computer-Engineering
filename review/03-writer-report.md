# Chapter 3 (Basic Mathematics: Sets, Functions, Coordinate Geometry) writer report

## Final checks
```
PASS chapters/03-math-basic.tex  (72 questions)
OK 03-math-basic.pdf  pages=18  big-overfull-boxes=0
```
Answer verification: `build/parts/03/verify.py` (sympy/numpy), 76 of 76 checks passed.

## Questions (72; target 40)
| Tag type | Count |
|---|---|
| `\tagmodel{m1_promod_bea2074}` (BEA Thapathali 2074 mock) | 3 |
| `\tagext{Online MSc MCQ compilation}{m1_scribd_sectiona}` | 2 |
| `\tagpractice` | 67 |
| `\tagpast` | 0 (no public IOE MSc past papers) |

Answer letters: a 18, b 18, c 18, d 18; no run longer than 2. Research items keep their original option order.

By subtopic: sets 13, functions 16, points/lines/pair of lines/rotation 10, circles 6, conics 9, 3-D geometry 18.

## Subtopics covered (theory)
- Sets: laws, De Morgan, symmetric difference, inclusion-exclusion (2 and 3 sets), power set and relation counts, bounds.
- Relations and functions: types, counting functions/injections/onto maps, inverses (incl. the self-inverse Mobius form), composition, domain/range rules, periods, even/odd.
- 2-D: point formulas, line forms, distances, foot/image, concurrency, bisectors, pair of lines and conic classification, shift/rotation of axes.
- Circles: general form, tangent condition and length, chord length, two-circle relations, orthogonality, common tangents.
- Conics: comparison table for parabola/ellipse/hyperbola, conjugate and rectangular hyperbolas, shifted conics, TikZ ellipse figure.
- 3-D: direction cosines/ratios, cube-diagonal facts, planes, line-plane angle, lines in space (shortest distance, coplanarity, foot), sphere (sections, tangent plane), cone and cylinder.

## Research questions
- All 5 basic-math items in research/math-1.md (Q1-Q5) are included: 3 BEA (set identity, hyperbola eccentricity, cube diagonals) and 2 Scribd (n(A u B), inverse of 2x+3).
- BEA Q1's scan reads "(A u B)' and (A' n B)". It is read as the union, which matches the highlighted answer A'. The solution says so.
- No source key errors were found among these 5 items.

## Concerns / notes
- Build parts and scratch files are in build/parts/03/: theory t1-t3.tex, bank1.py, bank2.py, verify.py, assemble.py. Re-running assemble.py regenerates the chapter with the same letter layout (seeded).
- No new bib entries and no new macros.
