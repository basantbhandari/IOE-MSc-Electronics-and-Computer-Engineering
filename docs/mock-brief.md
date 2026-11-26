# Mock Test Writer Brief (read fully before writing)

You write ONE full-length mock test for an xelatex prep book for the IOE (Tribhuvan University,
Nepal) M.Sc. entrance, Electronics & Computer Engineering stream. Readers are B.E. graduates
aiming for rank 1. Real exam: CBT MCQ, 2 hours, 10% negative marking.
Repo root: /Users/basantbabubhandari/Documents/Projects/IOE-MSc-Electronics-and-Computer-Engineering

ALSO READ docs/chapter-brief.md: its "MCQ rules", "LaTeX rules", "Writing large files" and
"Robustness" sections apply to you unchanged (macros, tags, one correct option, distractors,
raw strings, verify every answer computationally, write in parts). Read preamble.tex and look
at chapters/01-english-reasoning.tex lines 520-640 for how reading passages are laid out inside
the mcqs environment.

## Tool rules (IMPORTANT)
You run in the background with NO approval channel: heredocs into an interpreter
(`python - <<EOF`), `python -c`, and the execute_code tool are BLOCKED. Write every script with
write_file into build/parts/mockK/ and run it as a plain file (`.venv/bin/python f.py`,
`clang++ -std=c++17 q.cpp -o q && ./q`). Do not commit. Do not spawn subagents. Touch only
your own files.

## Output
`mocks/mockK.tex` (K given in your task), body content only. Skeleton:
```
\chapter{Mock Test K}\label{mock:K}
<instructions box: 100 questions, 1 mark each, 120 minutes, -0.1 per wrong answer,
 suggested time split: English 10 min, Mathematics 50 min, EC 50 min, review 10 min>
\section{Questions}
\begin{mcqs}
\subsection*{Section A: Communication English (Q1--10)}
\subsection*{Section A: Mathematics (Q11--50)}   (with \paragraph*{...} or small headings per topic optional)
\subsection*{Section B: Electronics and Computer Engineering (Q51--100)}
\end{mcqs}
\section{Answer Key}      \begin{answerkey} \ans{1}{x} ... \ans{100}{x} \end{answerkey}
\section{Score Sheet}     (table: section | questions | correct | wrong | blank | net = C - 0.1W,
                           rows English 10 / Mathematics 40 / EC 50 / Total 100, empty cells to fill
                           in; then a per-topic error tally table with the topic list below and a
                           "chapter to revise" column referencing \ref{ch:...}; then a short
                           band guide: 75+ excellent, 60-75 good, 45-60 needs work, <45 rebuild.)
\section{Solutions}       \begin{solutions} \sol{1}{...} ... \sol{100}{...} \end{solutions}
```
Exactly ONE \begin{mcqs} environment; all 100 questions inside it, numbered 1..100 in order.

## Exact composition (100 questions, 1 mark each, user-confirmed)
English (10): TC/SE 2; reading 4 (two NEW passages of 150-300 words, 2 questions each;
  label stems "(Passage A)" / "(Passage B)" and print each passage as a paragraph inside mcqs
  before its questions); error spotting 2 (segment (a)/(b)/(c)/(d) No error layout);
  analogies 2.
Mathematics (40): Basic math (sets/functions/2D-3D coordinate geometry) 3; Algebra 8;
  Vector analysis 6; Calculus 12; Statistics & probability 3; Trigonometry & logarithm 4;
  Transforms (Laplace, Fourier series) 4.
EC (50): Electrical circuits 5; Electronics circuits 10; Computer architecture & digital
  logic 10; Computer networks 5; Communication systems 4; OOP in C++ 8; Discrete structure 8.
Within each topic, sample DIFFERENT syllabus bullets (see docs/chapters.md) rather than
repeating one subtopic.

## Question rules
- All questions NEW and tagged \tagpractice. Do NOT copy questions from chapters/*.tex
  (similar style is fine; same numbers/wording is not). Your task message gives the mock's
  difficulty profile and a "flavour" so the four mocks differ.
- Exactly one correct option; plausible distractors from real mistakes.
- Correct letters: 22-28 of each of a/b/c/d over the 100; no run longer than 3.
- Verify every computable answer with a script before writing the key. Compile every C++
  snippet. A wrong key is the worst defect.
- Solutions: 1-4 lines each, key step plus why the tempting distractor is wrong.

## Done criteria
1. `python3 tools/check.py mocks/mockK.tex` -> PASS (100 questions).
2. `tools/build_one.sh mocks/mockK.tex <16+K>` -> OK. Fix errors and the worst overfull boxes.
   (Undefined \ref warnings to chapters are expected in a standalone build.)
3. Write `review/mockK-writer-report.md`: per-topic counts (must match the composition
   exactly; produce the counts with a script from a topic list you keep in
   build/parts/mockK/topics.txt, one line `n topic` per question), letter distribution,
   difficulty split, concerns.
