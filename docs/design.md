# IOE MSc Entrance (EC stream) Preparation Book: Design

## Intent
A self-study book, compiled with MacTeX, that takes a B.E. graduate to a top
rank in the IOE MSc entrance, Electronics & Computer Engineering (EC) stream.
Exam: CBT MCQ, 2 hours, Section A 45 Q / 50 marks (English 10 + Math 40),
Section B 50 Q / 50 marks (EC), 10% negative marking.

## Goals
- Cover the official syllabus (2080-2082 brochure) topic by topic, with pages
  in proportion to marks.
- Each topic: concise theory, a formula/fact box, shortcuts and traps,
  worked examples, then 40-80 MCQs. Each chapter ends with an answer key and
  worked solutions.
- Collect every publicly available past, memory-based, and official model
  question. Tag each with its source/year, e.g. [Past 2079*] (*memory-based)
  or [Model]. Label original questions as [Practice].
- 3-4 full-length mock tests (95 Q, exact section split) with keys,
  solutions, and a scoring sheet that includes negative marking.
- Exam strategy chapter: time plan, guessing math under -10% (guess when
  you can eliminate even 1 option), and weightage-driven priorities.
- Target 500-700 pages.

## Non-goals / anti-goals
- No copying of copyrighted textbook prose. Notes are written fresh.
  Questions taken from public sources are cited.
- No invented "past paper" claims. If a question's provenance can't be
  verified, it is marked [Practice], never [Past].
- No wrong answer keys. Every MCQ gets independently re-solved during
  verification. A book with wrong keys is worse than a smaller book.

## Approach (chosen)
Parallel agent pipeline, me as editor/integrator:
1. Research: one subagent per syllabus block searches the web (IOE
   brochures, Scribd/blog memory-based sets, coaching model sets, BE
   past papers of the matching IOE courses) and writes findings plus sources
   to `research/<block>.md`.
2. Writing: subagents write `chapters/<nn>-<topic>.tex` using the shared
   macros in `preamble.tex`, working from the research files.
3. Verification: a separate subagent independently re-solves each chapter's
   MCQs and reports mismatches. I fix them.
4. Integration: `main.tex` plus `latexmk -xelatex`. Must compile with zero
   errors, and I check the page count and a few rendered pages.

Rejected: writing everything sequentially by myself (too slow, and quality
drops across ~600 pages). Rejected: a pure question bank (the user chose the
full book).

## Structure
- Front matter: how to use, exam pattern, weightage table, strategy.
- Part I  Communication English (critical reasoning, text completion,
  sentence equivalence, reading, error analysis, technical word usage,
  analogies).
- Part II Mathematics (7 chapters matching the syllabus).
- Part III EC (7 chapters: Circuits, Electronics, Computer Architecture,
  Networks, Communication, OOP/C++, Discrete Structure).
- Part IV Mock tests 1-4, answer keys and solutions.
- Appendix: formula sheets (quick revision), source bibliography.

## Technical
- xelatex via latexmk. Packages: amsmath/amssymb, tcolorbox (note, formula,
  trap boxes), circuitikz (circuits), tikz (graphs/automata), listings (C++),
  hyperref, enumitem. A4, 11pt, two-sided book.
- MCQ macro: `\mcq{stem}{a}{b}{c}{d}` renders a numbered question with options
  (a)-(d). The solutions section is written explicitly at the chapter end.
- Directory: `main.tex`, `preamble.tex`, `chapters/`, `mocks/`,
  `research/`, `docs/`, `build/` (output). Git repo initialised for history.

## Left to the builder
Exact MCQ counts per topic, scaled by weightage: high-mark topics like
Calculus (12) get ~80, 3-mark topics get ~40. Figure choices. Wording.
