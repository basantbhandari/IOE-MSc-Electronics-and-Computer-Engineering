# Chapter 1 writer report: Critical Reasoning (TC, SE, Reading)

File: `chapters/01-english-reasoning.tex` (label `ch:eng1`, 6 marks)

## Done criteria
```
PASS chapters/01-english-reasoning.tex  (69 questions)
OK 01-english-reasoning.pdf  pages=25  big-overfull-boxes=0
```
One overfull box remains, at 1 pt, in a \mcqlong option. It is harmless.

## Resume
- Kept the interrupted writer's theory (`build/parts/01/theory.tex`) unchanged apart from two fixes:
  - The chapter title had a 24 pt overflow, so I added a manual line break.
  - The expected-value tabular in the negative-marking formulabox was 60 pt overfull, so I made it inline. I re-checked the values: +0.35, +0.53 and +0.9.
- Question batches are in `build/parts/01/q*_*.tex`, with keys and solutions in `k*_*.txt`.
- `build/parts/01/assemble.py` rebuilds the chapter. It replaces `BLANK` with a blank, numbers the keys and solutions, checks the per-part counts, reports passage word counts and letter runs, and adds paragraph spacing inside the passage boxes.

## Question counts (69 total; target 45)
| Tag | Count |
|---|---|
| `\tagmodel{eng_promod_bea2074}` (BEA 2074) | 3 (1 TC, 2 CR) |
| `\tagmodel{eng_scribd_sectiona}` | 10 (2 TC, 2 SE, 6 RC on Passage A) |
| `\tagext{GRE (ETS)}{eng_ets_gresample2023}` | 5 (3 TC, 2 SE) |
| `\tagext{GRE (ETS)}{eng_ets_grepractice2004}` | 1 (TC) |
| `\tagpractice` | 50 |
| `\tagpast` | 0 (none exist) |

By type:
- Text completion: 18 (1-, 2- and 3-blank)
- Sentence equivalence: 11
- Reading: 32 (Passage A plus 6 original passages, B to G)
- Short critical-reasoning arguments: 8

TC and SE together give 29 items, against a target of 20 or more.

Answer letters: a 16, b 18, c 19, d 16. No run of three or more.

## Reading passages (original)
Each passage is 234–258 words, with 4–5 questions:
- B: edge vs cloud computing (technical)
- C: benchmark overfitting in ML (academic)
- D: GLOFs, Dig Tsho and Tsho Rolpa (general)
- E: the end of Dennard scaling (technical)
- F: the Jevons rebound effect (academic)
- G: Nepal micro-hydro sustainability (general)

Passage A is the 66-word coaching passage.

## Sentence equivalence
Every SE item is single-answer: four options, each a pair of words, with exactly one correct pair. A notebox in the theory explains why: the exam is a single-answer CBT, so the GRE "pick two of six" format cannot be marked. The ETS and Scribd two-answer items were converted to this format, and each solution says what was changed.

## Edits to found items (each noted in its solution)
- **BEA TC:** "Through" corrected to "Though". The 5th option, *improvident*, was dropped because it was too close to the key.
- **BEA CR:** typos fixed. The 5th option (out of scope) was dropped from each item. Both keys (A, D) were verified as correct.
- **ETS 1-blank TC and 2004 sentence completion:** cut to 4 options. Multi-blank items were converted to option sets.
- **Scribd SE 15:** the source key "rigid and complex" is invalid because the two words are not synonyms. I added *inflexible* and made the key "rigid, inflexible".
- **Scribd RC:** options were reordered to spread the answer letters.
  - The "implicit assumption" item is really an explicit premise; the solution says so.
  - The "strengthen" option was sharpened slightly to match the passage's claim.

## Omitted research items
- **ETS RC items 16–19:** omitted to avoid reproducing the copyrighted GRE passages verbatim. Two of them are also "select all that apply" items, which do not fit a single-answer exam.
- **BEA error-spotting (item 4), BEA analogy (item 5) and ETS analogy (item 25):** these belong to chapter 2.

## Concerns
- The English item count and marks per item (about 5 items × 2 marks) are inferred, not official. The theory says so.
- The passage facts (Dig Tsho 1985, Tsho Rolpa lowered 3 m in 2000, Dennard 1974, Jevons 1865) are given in hedged wording. No question depends on outside knowledge.
- No new bib entries, and no new macros.
