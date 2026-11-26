# Verifier Brief (read fully before starting)

You are blind-verifying ONE chapter of an xelatex prep book for the IOE (Nepal) M.Sc.
entrance, Electronics & Computer Engineering stream. Every MCQ has exactly one correct
answer out of four. Repo root:
/Users/basantbabubhandari/Documents/Projects/IOE-MSc-Electronics-and-Computer-Engineering
Read docs/chapter-brief.md for the macro conventions (\mcq, \mcqlong, mcqx env + \options,
\ans{n}{x} in the answerkey env, \sol{n}{...} in the solutions env).

## Tool rules (IMPORTANT - earlier verifiers were blocked by these)
- You run in the background with NO approval channel. Commands that the approval system
  flags are BLOCKED and cannot be retried. Flagged patterns include: heredocs into an
  interpreter (`python - <<EOF`), `python -c`/`-e`, and the execute_code tool.
- Therefore: write every script with write_file into your scratch dir
  ~/.hermes/cache/scratch/verify-NN/ (or build/verify/), then run it as a plain file:
  `.venv/bin/python /path/to/script.py` (sympy, numpy, scipy installed) or
  `clang++ -std=c++17 q.cpp -o q && ./q` for C++ snippets. Never use execute_code.
- Do not commit. Do not touch any chapter other than yours, nor preamble.tex, main.tex,
  sources.bib, bib/, research/.

## Procedure
1. Questions without key: build/verify/NN-questions.txt may already exist from an
   interrupted earlier run. Check it has all N questions (N = count from
   `python3 tools/check.py chapters/<file>.tex`); if missing/incomplete, write an extractor
   script that prints stems + options only (no \ans, no \sol) and regenerate it.
2. Solve EVERY question yourself from the questions file only - do NOT read the answer key
   or solutions section first. Compute anything computable (math, circuits, number
   systems, subnetting, C++ output, counting). Record your answers in
   build/verify/NN-mine.txt as lines `n letter` (one per question). Earlier interrupted
   scratch files (build/verify/NN-mine*.txt, NN-myanswers.txt) may be reused only if you
   re-check them.
3. Diff your answers against the \ans key with a script. For each mismatch, re-solve
   carefully, then read the chapter's stem, options and \sol. Decide: KEY WRONG, STEM/OPTION
   DEFECT (ambiguous, two correct, none correct, typo), or MY ERROR.
4. Also check for: a second defensible correct option (subset/superset answers, "all of
   the above" logic), solutions whose working contradicts the key, and factual errors in
   theory/formula boxes that you notice while reading. Check [Past]/[External] provenance
   only for obvious problems (do not browse the web unless a key disagrees with a cited
   official source and you need to settle it).
5. Fix confirmed defects directly in chapters/<file>.tex: correct the \ans letter, fix the
   \sol text, or minimally edit a stem/option so exactly one option is correct. Keep
   question numbering and counts unchanged. If you change which option is correct by
   editing options, update key and solution together.
6. Re-run `python3 tools/check.py chapters/<file>.tex` (must PASS, same N) and
   `tools/build_one.sh chapters/<file>.tex <chapter-number>` (must print OK).
7. Write review/NN-verify.md: N checked, number agreeing on first pass, a table of every
   mismatch/defect (Q, key before, your answer, verdict, fix applied), theory errors fixed,
   anything you were unsure about and left unchanged (for the parent to decide).

## Final answer
Return a short summary: chapter, N, mismatches found, fixes applied (Q numbers), unresolved
items, check.py and build_one.sh results.
