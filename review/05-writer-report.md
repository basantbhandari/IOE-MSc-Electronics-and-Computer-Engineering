# Chapter 5 writer report: Vector Analysis (`chapters/05-vector.tex`)

I resumed the interrupted job and kept its theory and question files. The chapter is assembled by
`build/parts/05/assemble.py` from `theory.tex`, `qs1.py` and `qs2.py`. The script assigns the answer letters with a fixed
seed so they stay balanced, and it never puts the same letter three times in a row.

## Done criteria
```
PASS chapters/05-vector.tex  (64 questions)
OK 05-vector.pdf  pages=18  big-overfull-boxes=0
```
There is one small overfull box left (7.9pt). It is in the shared bibliography entry `m1_tu_brochure2081`, not in this chapter.

## Question counts (64; target 45)
| Tag | Count |
|---|---|
| `\tagmodel{m1_promod_bea2074}` (BEA Thapathali mock) | 6 |
| `\tagext{GATE EC 20xx}{m1_examside_ecevc}` | 6 |
| `\tagext{GATE CS 2017}{v5_gatecs2017s1q30}` | 1 |
| `\tagext{Online MCQ compilation}{m1_scribd_sectiona}` | 7 |
| `\tagpractice` | 44 |
| `\tagpast` | 0 |

The answer letters are spread a=b=c=d=16.

## Subtopics (sections)
1. Scalars, vectors and products of two vectors
2. Products of three vectors (box product, vector triple product)
3. Products of four vectors and the reciprocal system
4. Vector differentiation and the gradient (directional derivative, normals, angle between surfaces)
5. Divergence, curl and identities. I added a note box with the cylindrical and spherical forms, plus 2 questions on them.
6. Line integrals and conservative fields
7. Surface and volume integrals; Green, Stokes and Gauss

Each section has a formula box, a tip box, a trap box and 2-3 worked examples. The theory runs about 9 pages.

## Research coverage
- I used all 20 vector questions from `research/math-1.md` (Q38-Q57) and omitted none.
- I corrected these source errors and noted each one in its solution:
  - **Q43 (Scribd):** the key gives the reversed BAC-CAB form. The correct form is used here.
  - **Q45 (Scribd):** none of the options was correct. The value is 17, and the options are rebuilt around it.
  - **Q44:** option "None" is replaced by a distractor.
  - **Q38 (BEA):** the stem had a missing phrase, now restored.
  - **Q52 (GATE 2005):** the source showed "->" where a minus sign belongs. The options are rewritten cleanly.
- I tagged the Scribd compilation as `\tagext{Online MCQ compilation}`. It is not an exam and not a coaching mock, so the brief has no exact mapping for it.

## Verification
- `build/parts/05/verify.py` checks every numeric and symbolic answer with sympy (`.venv/bin/python`). All 64 keys match.
- Identity-type answers are also checked symbolically: the four-vector identities, the Jacobi identity, the reciprocal volume, and the BAC-CAB sum.

## Concerns / notes for parent
- **New macro:** the preamble has no `\oiint`. I defined it with `\providecommand{\oiint}{...}` at the top of the chapter, using an `\ooalign` of `\iint` and `\bigcirc`. If another chapter needs it, move it to `preamble.tex`.
- **GATE EC 2017 label:** research gives "Set 2" in the heading, but the URL says set-1. The tag reads only "GATE EC 2017".
- Nothing was committed to git.
