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
Verify batch A FAILED (all 10): children hit HTTP 429 usage limit and approval BLOCKs (heredoc/-c/execute_code flagged, no approval channel in background). No chapter edits made; partial question extracts in build/verify/.
Resume 2026-11-26 21:30: wrote docs/verify-brief.md (file-script-only tool rule). Re-dispatching verify in two batches of 8: V1 = ch 12,11,6,4,14,10,16,15; V2 = ch 13,3,1,2,5,7,8,9.
Verify V1 dispatched (deleg_10a2dd30): ch 12,11,6,4,14,10,16,15. V2 (13,3,1,2,5,7,8,9) after V1 returns.
V1 complete: ch 4,6,10,11,12,14,15,16 verified (1 key fix: 12.Q132 b->c per GATE CS 2005; 12.Q137/142/179, 11.Q48/74 two-answer fixes; solution/typo fixes). Parent: 12.Q94 stem made explicit (rounding). Full build 408pp OK. V2 dispatched (deleg_32cec409): ch 13,3,1,2,5,7,8,9.
V2 complete: ch 1,2,3,5,7,8,9,13 verified; 0 key changes. Fixes: 13.Q33 stem (jam assumption -> 512 unique), 13 seq-bits formula, solution/theory text in 1,3,5,8. Parent: 07.Q2/Q12 'population variance'; ch1 intro marks wording. All 16 chapters verified. Full build 408pp OK. Next: Task 6 mocks.
Task 6+7 dispatched (deleg_076f6c3b): mocks 1-4 (docs/mock-brief.md) + appendix/formula-sheets.tex. Then: blind-verify mocks, dedupe stems vs chapters, final build.
Mocks 1-4 + appendix written (deleg_076f6c3b), check PASS. Dedupe scan: build/verify/mock-dups.json (85 fuzzy hits). Next: mock verify+dedupe per docs/mock-verify-brief.md.
Mock verify+dedupe dispatched (deleg_e16fcffa). Book currently 508 pp incl. mocks+appendix.
Mock verify (deleg_e16fcffa): mocks 1,2,3 complete — 0 key changes; 9/19/10 dup replacements. mock4 child interrupted (API retry) mid-replacement; RESUME dispatched (deleg_c0ecdba0).
mock4 RESUME complete (deleg_c0ecdba0): 0 key changes; 46 dup replacements + 4 rewordings; check PASS. Committed.
Build switched to Makefile (latexmk -xelatex, no Python). Cleanup: removed tools/build_book.sh, chapters/00-sample.tex, build/{verify,parts,single} scratch, root aux files, unused \tagpast/\vect macros. Final: 510 pp, 0 errors, 1,495 chapter Q + 400 mock Q.
