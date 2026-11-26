# Appendix writer report: Formula Sheets

File: `appendix/formula-sheets.tex` (included by `main.tex` after `\appendix` via `\inc{appendix/formula-sheets}`).
Helper files: `build/parts/appendix/extract.py` (pulls every formulabox/tipbox/trapbox from chapters 01-16 into
`build/parts/appendix/boxes-NN.txt`, which were used as the transcription source).

## Structure

`\chapter{Formula Sheets}\label{app:formulas}`. There is one `\section` per chapter, in book order. Each section
starts on a new page and opens with "See Chapter~\ref{<label>}", using the labels from docs/chapters.md.
A final section, **Constants, Units and Number Facts**, covers powers of 2, SI prefixes, a dB table, physical and
mathematical constants, factorials/derangements/Bell numbers, electrical units and the hex/binary table. Its Laplace
pairs point back to the transforms sheet so they are not repeated.

Layout:
- Body text is `\small` in two columns (multicols), with full-width tables where a table is too wide for a column.
- Green **Tip:** and red **Trap:** tags carry the tipbox and trapbox content.
- No `\usepackage` is used. Local macros use `\providecommand` (`\fsh`, `\fstip`, `\fstrap`, `\fsbad`, `\fsgood`,
  `\fssee`, plus `\oiint`, copied from ch05). The new environment names are `fsmc`, `fsfull` and `fsl`.
- Labels are prefixed `app:formulas:`.

The English sheets contain:
- the signal-word table;
- the 10-point grammar checklist, followed by the agreement, tense, gerund, article, preposition, pronoun,
  parallelism and noun rules;
- the full 22-row analogy relation catalogue;
- the tone-word table, CR question families and classic flaws;
- the academic-usage and confusable lists.

Besides the boxes, a few short body tables were included because they are core revision items:
- trig values (ch08) and Parseval (ch09);
- IP classes, OSI layers and ports (ch13);
- IEEE-754 and flip-flop equations (ch12);
- CE/CB/CC, feedback-topology and oscillator tables, plus 741 parameters (ch11);
- the BER and line-code tables (ch14);
- visibility modes (ch15);
- Euler/Hamilton conditions and the algorithm table (ch16).

## Page count

Standalone (`tools/build_one.sh appendix/formula-sheets.tex`): **25 pages**, `OK ... big-overfull-boxes=0`.
The only remaining warnings are small underfull lines in the English columns and one 2.2 pt overfull vbox.

| Section | Pages (approx.) |
|---|---|
| Ch1 Critical reasoning | 2 |
| Ch2 Error analysis and analogies | 3 |
| Ch3 Sets, functions, coordinate geometry | 2 |
| Ch4 Algebra | 2 |
| Ch5 Vector | 1 |
| Ch6 Calculus | 2 |
| Ch7 Statistics | 1 |
| Ch8 Trig and log | 1 |
| Ch9 Transforms | 1 |
| Ch10 Circuits | 2 |
| Ch11 Electronics | 2 |
| Ch12 Computer architecture | 1.5 |
| Ch13 Networks | 1 |
| Ch14 Communication | 1 |
| Ch15 OOP | 1 |
| Ch16 Discrete | 1 |
| Constants | 1 |

This is at the low end of the 25-40 target. The sheets are dense rather than padded. If more pages are wanted,
switching `\small` back to `\normalsize`, or `\arraystretch` from 1.15 to 1.3, scales the total to about 30-35 pages
without any content change.

## Inconsistencies found between chapters (not fixed; chapters untouched)

1. **Range of the ln(1+x) series.**
   - ch04 (formulabox "Progressions"): `-1 < x <= 1`. It then uses x = 1 to get ln 2.
   - ch06 (formulabox "Maclaurin Series"): `|x| < 1`, which omits the convergent endpoint x = 1.
   - Not a wrong formula, but the two statements differ. The appendix uses ch04's form.
2. **Notation swap in the function-counting formulas.** The results are equivalent, but a student comparing the two
   boxes may misapply the letters.
   - ch03 (formulabox "Functions: counts and rules") uses |A| = m, |B| = n. Functions are n^m; onto functions are
     sum_k (-1)^k C(n,k)(n-k)^m.
   - ch16 (formulabox "Counting Relations and Functions") uses |A| = n, |B| = m. Functions are m^n; onto functions are
     sum_k (-1)^k C(m,k)(m-k)^n.
   - The appendix keeps each chapter's own convention and states |A|, |B| explicitly in both places.
3. **Bell numbers indexing (minor).** ch16 lists "Bell B_n: 1, 2, 5, 15, 52" without saying it starts at n = 1. The
   constants table in the appendix shows B_0 ... B_5 = 1, 1, 2, 5, 15, 52.
4. **SAR conversion time (minor wording difference).**
   - ch11 formulabox and ch12 give T_c = n T_clk.
   - ch11 tipbox says "n (or n+2) clocks".
   - Not contradictory, but worth a cross-reference note.

Formulas cross-checked and found **consistent** between chapters:
- Superheterodyne image frequency, Friis and T_e (ch11 vs ch14).
- ADC LSB, % resolution and SQNR (ch11, ch12, ch14).
- Hamming bound and d_min rules (ch13 vs ch14).
- Relation counts (ch03 vs ch16).
- IVT/FVT conditions (ch09 vs ch10).
- Tank dynamic resistance L/(Cr) (ch10 vs ch11).
- Damping terminology (ch06 vs ch10).
- Natural-number sums (ch04 vs ch16).
- Period facts (ch03 vs ch08).
- Envelope-detector RC bounds (ch11 vs ch14).

Spot re-derivations done while transcribing (all correct in the chapters):
- Circulant determinant sign.
- Inverse of (ax+b)/(cx+d).
- Wallis examples (3pi/256, 2/35).
- The Euler-corollary table entries.
- Half-range coefficient tables.
- Onto 4 -> 3 = 36.
- Cache tag arithmetic in the ch12 tip.
- AM power fractions.
- Class-B efficiency.

## Build checks

- Standalone: `tools/build_one.sh appendix/formula-sheets.tex` printed
  `OK formula-sheets.pdf  pages=25  big-overfull-boxes=0`.
- Full book: `latexmk -g -xelatex -interaction=nonstopmode main.tex` from the repo root.
  - Exit 0, no `!` errors, no LaTeX errors. Output: `main.xdv (490 pages)`.
  - Appendix A "Formula Sheets" runs from p. 441 to p. 466, and the bibliography starts on p. 467.
  - Every `See Chapter~\ref{ch:...}` resolves: no `Reference ... undefined` lines in main.log.
  - The generic "There were undefined references" warning and biblatex's "Please (re)run BibTeX" were
    already in the pre-change main.log (fall-back bibtex backend). They did not come from the appendix.
  - No overfull boxes are reported from the appendix file.
- `latexmk -g` was needed: plain `latexmk` reported "Nothing to do" because the newly created appendix file was not
  yet in `main.fdb_latexmk`.
