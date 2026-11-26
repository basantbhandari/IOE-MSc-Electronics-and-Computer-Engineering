# Mock Verifier Brief (read fully before starting)

You verify ONE mock test, mocks/mockK.tex (100 MCQs, one correct option of four), of an xelatex
prep book for the IOE (Nepal) M.Sc. entrance, EC stream. Repo root:
/Users/basantbabubhandari/Documents/Projects/IOE-MSc-Electronics-and-Computer-Engineering
Read docs/verify-brief.md (tool rules + blind-verify procedure; they apply to you, with
"chapter" = your mock, NN = mockK, chapter number for build_one = 16+K) and docs/mock-brief.md
(composition and question rules).

## Job, in order
1. BLIND VERIFY exactly as in docs/verify-brief.md steps 1-6 (questions file
   build/verify/mockK-questions.txt, your answers build/verify/mockK-mine.txt). Solve before
   reading the key. Compile every C++ snippet. Fix confirmed key/stem/option/solution defects.
2. DE-DUPLICATE. build/verify/mock-dups.json lists, for your mock, stems that look similar
   to a question in a chapter or in an EARLIER mock (`dup_of`, `other` = the other stem; it
   was matched by fuzzy text similarity, so some are false positives). For each entry, find the
   other question (grep its stem in the dup_of file) and compare stems AND options:
   - REPLACE if it is effectively the same question: same expression/numbers/data, or a
     trivially re-numbered copy whose solution is identical step for step and whose answer a
     reader of the other question would simply remember. Also replace if the other's options
     are the same set.
   - KEEP if the data differ and the reader must actually re-solve (template similarity is
     fine: e.g. a different cubic, a different subnet).
   A replacement must: stay in the same topic (the composition must not change), keep the
   SAME key letter (to preserve the letter balance), be new (grep chapters/ and mocks/ for its
   key expression), be verified by a script you run, and come with a fresh \sol.
   Also check for duplicates INSIDE your own mock.
3. Edit mocks/mockK.tex directly. The generator sources in build/parts/mockK/ become stale;
   write the line "mockK.tex hand-edited after generation by verifier; do not regenerate" to
   build/parts/mockK/STALE.txt.
4. Re-run `python3 tools/check.py mocks/mockK.tex` (PASS, 100) and
   `tools/build_one.sh mocks/mockK.tex <16+K>` (OK).
5. Write review/mockK-verify.md: blind agreement count, each defect and fix, each dup entry
   with KEEP/REPLACE and a one-line reason, the replacements (Q, topic, letter, how verified),
   and the final letter distribution (count it with a script).

Do not commit. Touch only mocks/mockK.tex, review/mockK-verify.md, build/verify/mockK-*,
build/parts/mockK/STALE.txt and your scratch dir.
