# Chapter Writer Brief (read fully before writing)

You are writing ONE chapter of an xelatex prep book for the IOE (Tribhuvan University,
Nepal) M.Sc. entrance exam, Electronics & Computer Engineering stream. Readers are B.E.
graduates aiming for rank 1. Exam: 100-mark CBT MCQ, 2 hours, 10% negative marking.
Repo root: /Users/basantbabubhandari/Documents/Projects/IOE-MSc-Electronics-and-Computer-Engineering

## Inputs
- Your research notes: `research/<block>.md` (found past/model/other-exam questions with
  sources) and `research/<block>.bib` (bib entries for those sources).
- The macros: `preamble.tex` (read it). Example usage: any finished chapter, e.g. `chapters/04-algebra.tex`.

## Output
- The file `chapters/<NN>-<name>.tex` (given in your task). It contains ONLY body content
  (no \documentclass / \begin{document}).
- Bibliography: NEVER edit `sources.bib` directly (it is generated). Keys from
  `research/*.bib` are already available. If you need a NEW source, add it to
  `bib/<NN>.bib` (ASCII only, @misc with author/title/year/howpublished/url), then run
  `python3 tools/merge_bib.py` to regenerate sources.bib.

## Required chapter skeleton
```
\chapter[<Title>]{<Title>\quad{\normalsize\color{gray}[<marks> marks]}}\label{<label>}
<2-4 line intro: what is tested, how many questions, what to prioritise>
\section{<Subtopic 1>}  ... one section per syllabus bullet (merge tiny ones)
   theory (tight, exam-oriented prose, original wording -- no copying of textbooks)
   \begin{formulabox}...\end{formulabox}
   \begin{tipbox}...\end{tipbox}      (shortcuts / elimination tricks)
   \begin{trapbox}...\end{trapbox}    (classic wrong options)
   \begin{examplebox}...\end{examplebox} x 2-4 (worked MCQ-style examples)
\section{Practice Questions}
\begin{mcqs}
  ... ordered by subtopic; within a subtopic, Past/Model/External first, then practice
\end{mcqs}
\section{Answer Key}
\begin{answerkey} \ans{1}{c} \ans{2}{a} ... \end{answerkey}
\section{Solutions}
\begin{solutions} \sol{1}{...} \sol{2}{...} ... \end{solutions}
```
Theory length: about 1.5-2 pages per syllabus mark, 12-30 pages per chapter. Prefer
tables, formula boxes and bullet lists over paragraphs.

## MCQ rules (critical)
- Macros: `\mcq{<tag>}{<stem>}{<a>}{<b>}{<c>}{<d>}`; for long options use `\mcqlong`
  (same arguments). For stems needing code listings, use
  `\begin{mcqx}{<tag>} stem \begin{lstlisting}...\end{lstlisting} \options{a}{b}{c}{d} \end{mcqx}`.
  NEVER put lstlisting/verbatim inside \mcq arguments; use \code{} for short inline code
  (escape `_ # % & { } ~ ^` inside \code as \_ \# \% \& \{ \} \textasciitilde{} \textasciicircum{}).
- Tags:
  - `\tagpast{<year BS>}{<bibkey>}`: ONLY for IOE MSc entrance questions (memory-based)
    that your research file shows with a source.
  - `\tagmodel{<bibkey>}`: for IOE-official or coaching model-set questions from the research.
  - `\tagext{<label e.g. GATE EC 2019 / NEC Licence>}{<bibkey>}`: for other public exams.
  - `\tagpractice`: for every question you write yourself (most of them).
  Include EVERY relevant question from your research file for this chapter (deduplicated).
  If a found question has an error or no answer, fix or solve it and say so in the solution.
  Never label an invented question as Past/Model/External.
- Exactly 4 options and exactly ONE correct answer. Distractors must be the plausible
  mistakes (sign error, forgot factor 2, wrong formula, boundary case). Avoid "all of the
  above" except rarely. Spread the correct letters roughly evenly over a/b/c/d. No long runs.
- Difficulty mix: 30% easy (direct recall/formula), 50% medium (1-2 steps), 20% hard
  (multi-step, the rank-deciders). Every question should be solvable in under 2 minutes
  with a non-programmable calculator.
- Answer key numbers run 1..N in the same order as the questions. Solutions are numbered
  1..N. EVERY question has a solution: show the key step(s), and for conceptual items say
  why the tempting distractor is wrong. Solutions should usually be 1-4 lines.
- VERIFY EVERY ANSWER YOURSELF before writing the key: numerically/symbolically with
  `.venv/bin/python` (sympy, numpy and scipy are installed there) for math/circuits; by
  compiling and running with `clang++ -std=c++17` for C++ output questions (put snippets in
  /Users/basantbabubhandari/.hermes/cache/scratch/). A wrong key is the worst possible defect.

## LaTeX rules
- The engine is XeLaTeX. Use amsmath. Figures: circuitikz for circuits, tikz (automata,
  positioning libraries loaded) for graphs/FSAs/logic diagrams, pgfplots for plots. Keep
  figures small and simple; put a figure in an MCQ stem only via \begin{mcqx}.
- No \usepackage in chapter files. If you truly need a macro, define it with \providecommand
  at the top of your chapter and tell the parent.
- Avoid Unicode math symbols in source; use LaTeX commands. Straight ASCII quotes in code.
- Bib entries: escape `&` as `\&` in every field except url.
- If you generate LaTeX from Python strings, use raw strings (`r'...'`) so `\'`, `\t`, `\b`
  etc. survive, and check that quote characters did not end your strings early.
- `\label{}` names must be prefixed with your chapter label to avoid clashes
  (e.g. `ch:calculus:fig1`).

## Done criteria (run both and paste the final lines in your report)
1. `python3 tools/check.py chapters/<file>.tex` gives PASS (N questions) with N >= target.
2. `tools/build_one.sh chapters/<file>.tex <chapter-number>` gives OK ... pages=P.
   Fix every error. Also look at "big-overfull-boxes" and fix the worst ones.
3. Write the report to `review/<NN>-writer-report.md`: question counts by tag type, the
   subtopics covered, any research questions you omitted and why, and any concerns.
   Do NOT git commit (the parent commits). Do NOT spawn subagents.

## Writing large files
The chapter will be long (60-150 KB). Write it in several parts: create the file with the
theory, then append question batches (e.g. 20 at a time) together with matching key and
solution entries kept in separate scratch files, then assemble. Re-run the checker after
assembling. Do not try to emit the whole chapter in one tool call.

## Tag mapping for research sources
- BEA Thapathali / other coaching mock papers -> `\tagmodel{key}`.
- NEC licence (official model, or memory-based recall sets) -> `\tagext{NEC Licence}{key}` or `\tagext{NEC Licence 2080 (recall)}{key}`.
- GATE -> `\tagext{GATE CS 2010}{key}` (exam + year); PSC/Lok Sewa -> `\tagext{PSC}{key}`; GRE official -> `\tagext{GRE (ETS)}{key}`; GeeksforGeeks drills -> `\tagext{GfG}{key}`.
- No public IOE-MSc past questions were found, so `\tagpast` should normally NOT appear.
- Research notes flag some source keys as wrong. Re-solve every question; the key you publish must be correct, and the solution should note "source key says X; correct is Y".
- Research files contain GATE questions with numerical answers (no options). Convert them into 4-option MCQs and keep the \tagext label.

## Robustness (sessions can be interrupted)
- If your chapter file already exists, READ it and CONTINUE from where it stops; do not restart.
- Save progress to disk often: after the theory, and after every batch of 15-20 questions (keep scratch files for keys and solutions in build/parts/<NN>/).
