# Chapter 2 verification: Error Analysis and Analogies

File: `chapters/02-english-error-analogy.tex` (blind re-solve, verify-brief procedure)

- MCQs checked: **58** (check.py count 58)
- Agreement on the first pass: **58 / 58** (my answers: `build/verify/02-mine.txt`; questions: `build/verify/02-questions.txt`; diff: `build/verify/diff02.py`)
- Key changes: **none**
- Stem/option edits: **none**
- Theory errors fixed: **none** (I read the full theory section and found no factual errors)

## Mismatch / defect table

| Q | Key | Mine | Verdict | Fix |
|---|-----|------|---------|-----|
| — | — | — | No mismatches | — |

## Second-correct-option scan
I checked every item for a second defensible option (agreement items, "No error" items 11/17/22, usage items, and reversed or subset analogy pairs). None needed a fix. Notes:
- **Q1** (Vishnu, [Model]): the item has been re-segmented so that *told* is only in (c). The key (c) is unambiguous. The solution explains the change from the coaching paper.
- **Q11** (*data were*): keyed No error. *Data were* is correct in formal register. *Data was* is not offered, so there is no ambiguity.
- **Q56**: (a) and (b) are reversed (effect : cause). (c) *overload : tripping* is the only cause → effect pair.

## Uncertain, left unchanged (parent to decide)
- **Q41** *Mouse : Scamper* ([Model], coaching key (a) *Donkey : trot*). (b) *Cat : leap* is a weak competitor: a leap is a single action, not a gait, so (a) is still the best answer. The solution already calls the item weak. If you want it airtight, change (b) to a clearly wrong gait (for example *Snake : gallop*). I did not change it because the options reproduce the cited coaching item.
- Theory, line 136: "*much data* (informal) / *many data* (formal)". *Many data* is rare even in formal writing. This is stylistic, not wrong, so I left it.

## Checks
- `python3 tools/check.py chapters/02-english-error-analogy.tex` → PASS (58 questions)
- `tools/build_one.sh chapters/02-english-error-analogy.tex 2` → OK (20 pages, 0 big overfull boxes)
