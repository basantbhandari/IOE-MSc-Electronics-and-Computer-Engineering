# IOE MSc EC Entrance Book Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A 500-700 page xelatex book (notes + cited past/model questions + practice MCQs + 4 mocks) for the IOE MSc EC entrance.

**Architecture:** Shared `preamble.tex` defines every macro. Each chapter is one self-contained `.tex` file with its own question set, answer key, and solutions. A Python checker validates the structure of every chapter (Q count = key count = solution count, valid tags, valid answers) before compiling. Research, writing, and verification happen in parallel subagents. The parent integrates the results.

**Tech Stack:** MacTeX (xelatex, latexmk), tcolorbox, circuitikz, tikz, listings, enumitem, hyperref; Python 3 stdlib for checker.

**Spec:** `docs/design.md`

## Global Constraints
- Exam: CBT MCQ, 2 h, Sec A 45 Q/50 marks (English 10, Math 40), Sec B 50 Q/50 marks, -10% per wrong answer.
- Weightage (marks): Eng CR 6 (TC/SE 2, reading 4), Error 2, Analogy 2; Math basic 3, algebra 8, vector 6, calculus 12, stats/prob 3, trig/log 4, transforms 4; EC circuits 5, electronics 10, comp arch 10, networks 5, comm 4, OOP 8, discrete 8.
- MCQ targets per chapter: about 7 per syllabus mark, with a minimum of 40 per chapter. English chapters: 40 each.
- Tags: `\tagpast{<year BS>}{<bibkey>}` only when a public source shows the question. `\tagmodel{<bibkey>}` for official or coaching model sets. `\tagpractice` for original questions. Every bibkey must exist in `sources.bib`.
- Notes must be original prose. Copying textbook text is not allowed.
- Every MCQ has exactly 4 options and exactly 1 correct answer.

## Review Focus
- A wrong answer key. Pin: a separate verifier re-solves every MCQ (Task 5). The checker rejects keys outside a-d.
- Counts drift between questions, key, and solutions. Pin: `tools/check.py` asserts equal counts and sequential numbering.
- A [Past] tag without a real source. Pin: the checker asserts every bibkey resolves in `sources.bib`.
- Circuitikz/tikz figure errors breaking the whole build. Pin: each chapter compiles standalone via `tools/build_one.sh`.
- Unicode characters (Nepali dates, curly quotes) breaking fonts. Pin: xelatex with a font that has full coverage, and each chapter is built standalone.

---

### Task 1: Scaffold + macros + checker
**Files:** Create `main.tex`, `preamble.tex`, `sources.bib`, `chapters/00-sample.tex`, `tools/check.py`, `tools/build_one.sh`, `.gitignore`.
**Produces (interfaces every later task uses):**
- Boxes: `\begin{formulabox}[title]`, `notebox`, `trapbox` (common traps), `tipbox` (shortcuts), `examplebox`.
- Questions: `\begin{mcqs}` ... `\end{mcqs}`; inside, `\mcq{<tag>}{<stem>}{<a>}{<b>}{<c>}{<d>}`. Numbering is per chapter: `<chapter>.<n>`.
- Key: `\begin{answerkey}` `\ans{<n>}{<a|b|c|d>}` ... `\end{answerkey}` (multi-column table).
- Solutions: `\begin{solutions}` `\sol{<n>}{<text>}` ... `\end{solutions}`.
- Tags: `\tagpast{year}{key}`, `\tagmodel{key}`, `\tagpractice`.
- `tools/check.py <file.tex>...` exits 0 only if, for each file: #\mcq == #\ans == #\sol; the \ans and \sol numbers both run 1..N; every answer is in {a,b,c,d}; every tag bibkey is in sources.bib.
- `tools/build_one.sh chapters/x.tex` compiles a single chapter through a wrapper and returns nonzero on any error.
- [ ] Step 1: Write the checker and a deliberately broken sample (3 mcq, 2 ans). Run it and expect FAIL.
- [ ] Step 2: Write the macros and a correct sample. Run the checker and expect PASS. Run `latexmk -xelatex main.tex` and expect a PDF with 0 errors.
- [ ] Step 3: git init + commit.

### Task 2: Research (parallel, 6 subagents)
**Files:** Create `research/{english,math-1,math-2,ec-circuits-electronics-comm,ec-arch-networks,ec-oop-discrete}.md`.
Each file contains: the official syllabus lines; high-yield subtopics; every past, memory-based, or model question found, verbatim with its options, answer if known, URL and year; recurring question patterns. Sources: IOE entrance brochures, Scribd/blog memory-based sets, coaching model sets (e.g. BEATS, CaveStudy, Nepali Educate), IOE BE past papers of the matching courses, and GRE resources for the English pattern.
- [ ] Each subagent saves its file and returns a question count plus a source list. The parent merges the sources into `sources.bib`. Commit.

### Task 3: Front matter
**Files:** `frontmatter/{howto,pattern,strategy}.tex`.
Strategy content: the negative-marking expected-value math (+1 vs -0.1: blind guess EV = 0.25 - 0.075 = +0.175; after eliminating 1 option, EV = 0.333 - 0.067 = +0.267; so attempt everything you can narrow down), a 120-minute time plan, a priority table by marks per study hour, and a 30/60-day study schedule.
- [ ] Write it, compile it, commit.

### Task 4: Chapters (parallel subagents, batches of <=10)
**Files:** `chapters/01-english-reasoning.tex`, `02-english-error-analogy.tex`, `03-math-basic.tex`, `04-algebra.tex`, `05-vector.tex`, `06-calculus.tex`, `07-stats-prob.tex`, `08-trig-log.tex`, `09-transforms.tex`, `10-circuits.tex`, `11-electronics.tex`, `12-comp-arch.tex`, `13-networks.tex`, `14-communication.tex`, `15-oop-cpp.tex`, `16-discrete.tex`.
Chapter template: per syllabus subtopic → theory → formulabox → tipbox/trapbox → 2-4 examples. Then `\section{Practice Questions}` (past and model questions first, then practice questions, MCQ count as in Global Constraints). Then `\section{Answer Key}` and `\section{Solutions}`.
- [ ] Each subagent: write the chapter, then run `tools/check.py` → PASS and `tools/build_one.sh` → 0 errors before returning. Commit each chapter.

### Task 5: Verification (parallel)
- [ ] A fresh subagent for each chapter solves every MCQ blind (without the key), then compares with the key. It also checks theory for factual errors. It writes `review/<chapter>.md` with a list of mismatches.
- [ ] The parent resolves each mismatch, re-runs the checker and build, and commits.

### Task 6: Mock tests
**Files:** `mocks/mock{1..4}.tex`. Each mock has 100 Q, 1 mark each (user-confirmed): Sec A = English 10 Q (TC/SE 2, reading 2 passages × 2 Q = 4, error 2, analogy 2) + Math 40 Q in syllabus proportion; Sec B = EC 50 Q in syllabus proportion. All questions new, mixed difficulty. Includes key, solutions, and a score sheet.
- [ ] Write, check, verify blind (same as Task 5), build, commit.

### Task 7: Appendix + final build
**Files:** `appendix/formula-sheets.tex`, bibliography.
- [ ] Final `latexmk -xelatex main.tex`: 0 errors, the page count is in 500-700, the TOC is complete, and a few pages are spot-checked by screenshot. Report the page count and per-chapter MCQ totals, computed by script.
