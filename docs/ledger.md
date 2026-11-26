# SDD ledger — plan: docs/superpowers/plans/2026-11-25-ioe-msc-ec-book.md
Spec: docs/design.md

Ruling: Work in the fresh repo on main, no worktree — new empty folder, nothing to protect — cost if wrong: none.
Ruling: Research and chapter subagents run in PARALLEL (the skill says serial) — each writes disjoint files and only the parent commits, so there are no conflicts — cost if wrong: a merge fix-up.
Ruling: The verifier (Task 5) replaces the generic code-review step for chapters — a "blind re-solve" is the meaningful review for content — cost if wrong: weaker prose review; mitigated by the final review.
Ruling: biber is broken (lipo arm64 extraction) → biblatex backend=bibtex — avoids touching the user's TeX install — cost: only ASCII-safe bib entries.
Ruling: Mocks = 100 Q (Eng 10 / Math 40 / EC 50), per the user's correction.

Task 1: complete (commit a3b153c) — checker FAIL on broken sample, PASS on good; sample + book build 0 errors.
Task 3: complete (front matter built, 18pp)
Task 2: 5/6 research blocks complete; ec-circuits-electronics-comm interrupted, re-dispatched
Batch 1 dispatched (deleg_1dbf57ab): research ec1 + ch 1,2,4,5,6,12,13,15,16
Batch 1 interrupted ~20:50 (parent hit token limit); partial work in build/parts/NN + chapters/15 theory. Re-dispatched in RESUME mode (deleg_33ec4542). Next: batch 2 = ch 3,7,8,9,10,11,14 (10/11/14 need ec1 research .bib first).
Batch 1 complete: ch 1,2,4,5,6,12,13,15,16 PASS (848 Q); full book build 0 errors. ec1 research done (14 bib).
Batch 2 dispatched (deleg_1efc6bb6): ch 3,7,8,9,10,11,14. Brief: added bib & escape + python raw-string rule.
Batch 2 complete: ch 3,7,8,9,10,11,14 PASS. All 16 chapters: 1,495 Q. Verify batch A dispatched (deleg_1978c2a7): ch 3,4,6,10,11,12,13,14,15,16. Remaining verify: 1,2,5,7,8,9.
