# IOE-MSc-Electronics-and-Computer-Engineering

Preparation book for the IOE (Tribhuvan University) M.Sc. entrance examination,
Electronics & Computer Engineering (EC) stream.

## Entrance syllabus (IOE Entrance Examination Board, Information Brochure 2082 B.S.)

Source: [MSc Information Brochure 2082](https://ioepas.edu.np/6065), sections 2.2, 3.1 and 3.2.5.

### Exam pattern

- Computer-based multiple-choice test, 2 hours, all questions in English.
- Section A (common): 45 questions for 50 marks. Section B (stream): 50 questions, 1 mark each.
- 10% negative marking for each wrong answer.
- Non-programmable calculators allowed (bring your own).

### Section A: Communication English [10]

Depth: bachelor level.

1. Critical reasoning [6]
   - Text completion / sentence equivalence [2x1]
   - Reading passages [2x2]
2. Error analysis [2x1]
3. Analogies [2x1]

### Section A: Mathematics B [40x1]

1. Basic Mathematics [3]: sets and functions; two- and three-dimensional coordinate geometry
2. Algebra [8]: polynomials; complex numbers; sequence and series; permutation and combination;
   equations and inequalities; matrices and determinants; eigenvalues and eigenvectors,
   diagonalization; linear programming
3. Vector Analysis [6]: vector algebra (vectors and scalars, product of two, three and four vectors,
   reciprocal system); vector calculus (gradient, curl, divergence, line, surface and volume integrals)
4. Calculus [12]: limits and continuity; ordinary and partial differentiation; indefinite and
   definite integration; applications of derivatives and anti-derivatives; ordinary differential equations
5. Elementary Statistics and Probability [3]
6. Elementary Trigonometry, Logarithm [4]
7. Transforms [4]: Laplace transform, Fourier series

### Section B: Electronics and Computer Engineering (EC) [50x1]

Depth: B.E. level courses of T.U.

1. Electrical Circuit and System [5]: Ohm's law, Kirchhoff's laws; Thevenin's, Norton's and maximum
   power transfer theorems; active, reactive and apparent power (single and three phase), resonance;
   transient and steady-state analysis, pole-zero plots, two-port parameters
2. Electronics Circuit and System [10]: integrated circuit technology and device models; operational
   amplifier circuits and characterization; power supplies and voltage regulators; untuned and tuned
   amplifiers; oscillator circuits; DAC and ADC; instrumentation and isolation amplifiers;
   op-amp/bipolar-transistor logarithmic amplifiers; log-antilog circuit applications; communication
   circuits; switched power supplies; introduction to power electronics
3. Computer Architecture [10]: fundamentals of computer architecture and organization; number system;
   Boolean algebra; logic gates; combinational and sequential logic; A/D and D/A conversion; memory;
   instruction set; operating system and application program concepts; computer applications
4. Computer Networks [5]
5. Communication System [4]: analog and digital communication theory and systems
6. Object Oriented Programming Language [8]: OOP concepts; introduction to C++; operator overloading;
   encapsulation; polymorphism; inheritance; templates and file handling
7. Discrete Structure [8]: propositional and predicate logic; methods of proof and formal reasoning;
   binary relations; finite state automata; recurrence relations; graph theory and graph algorithms

## Build

Build the book (MacTeX: XeLaTeX + latexmk):

    make            # -> build/main.pdf
    make force      # full rebuild
    make view       # open the PDF
    make clean      # remove aux files
    make distclean  # remove all build output

Check question/answer structure after editing (plain python3, optional):

    python3 tools/check.py chapters/*.tex mocks/*.tex

Build one chapter on its own: `tools/build_one.sh chapters/03-algebra.tex 3`.
Sources of the past questions: `research/` and `sources.bib` (not printed in the book).
