# Mock Test 2 — blind verification and de-duplication

File: `mocks/mock2.tex` (100 MCQs). Verifier scripts: `build/verify/mock2-*.py`.

## 1. Blind verification
- Questions file `build/verify/mock2-questions.txt` (stems + options only, extracted by `mock2-extract.py`).
- I solved all 100 before reading the key (`build/verify/mock2-mine.txt`). Numerical items were checked with `mock2-calc.py` (sympy/numpy). All six C++ snippets (Q85–90) were compiled with `clang++ -std=c++17` and run (`mock2-cpp.py`). Outputs: `AB|ba`, `Db`, `5 16`, `6`, `7 2.5 a`, `122`.
- **First-pass agreement: 100/100.** No key errors and no stem or option defects. I found no option that is a second correct answer.
- Solution defect: the old Q93 \sol named the options in the wrong order. It said "the first is modus ponens", but option (a) was affirming the consequent and (b) was modus ponens. This went away when Q93 was replaced (see below).

## 2. Duplicate entries (`build/verify/mock-dups.json`, 25 for mock2)

| Mock2 Q | dup_of (Q) | Verdict | Reason |
|---|---|---|---|
| 14 | 04-algebra Q6 | REPLACE | Same cubic, same question, same options |
| 20 | mock1 Q21 | REPLACE | Same LP, same options |
| 22 | 05-vector Q5 | REPLACE | Same vectors except one sign of $\vec b$, same one-line method |
| 23 | 05-vector Q17 | REPLACE | Same edges, same question |
| 24 | mock1 Q25 | KEEP | Different $\phi$ ($yz^2$ vs $2yz$): the gradient must be redone (14/3 vs 13/3) |
| 31 | 06-calculus Q18 | REPLACE | Same question |
| 32 | mock1 Q31 | REPLACE | Same question, same option set |
| 33 | 06-calculus Q55 | REPLACE | Same integral |
| 34 | 06-calculus Q69 | KEEP | $\sin^4$ vs $\sin^5$: even vs odd Wallis case with a different answer form |
| 38 | 06-calculus Q82 | KEEP | Different curve ($2x$ vs $x$), so the limits and area must be recomputed |
| 45 | mock1 Q46 | REPLACE | Same LHS, only the RHS changes; the solution is identical step for step |
| 50 | 09-transforms Q47 | REPLACE | Same question |
| 51 | mock1 Q51 | KEEP | All circuit values differ; Thévenin must be redone |
| 53 | 10-circuits Q51 | REPLACE | Same R, L, C, same options |
| 60 | mock1 Q59 | REPLACE | Same source, resistor and Zener; only the load changes |
| 63 | 11-electronics Q70 | REPLACE | Same question |
| 64 | 11-electronics Q93 | REPLACE | Flash-ADC $2^n-1$ recall with only $n$ changed |
| 66 | mock1 Q67 | REPLACE | Same number, same option set |
| 67 | 12-comp-arch Q32 | KEEP | Different IEEE word (negative, different exponent and mantissa) |
| 68 | mock1 Q68 | KEEP | Different minterm set, so the K-map must be redone |
| 69 | mock1 Q69 | REPLACE | Same question, same option set |
| 81 | mock1 Q81 | REPLACE | Same carrier power, only $m$ changes; one-line formula |
| 93 | mock1 Q93 | REPLACE | Same correct option (modus ponens) and a shared distractor |
| 94 | mock1 Q94 | REPLACE | Same question, same option set |
| 97 | 16-discrete Q44 | REPLACE | Same question, same option set |

Internal duplicates: a pairwise difflib scan of the stems in mock2 found no pair above 0.75 similarity.

## 3. Replacements (19). Each keeps its topic and key letter.
Every replacement was grep-checked against `chapters/` and `mocks/` for its key expression. A final difflib scan was run against all chapters and mocks 1, 3 and 4. Verification scripts: `mock2-repl-verify.py`, `mock2-q23.py`, `mock2-q14q64.py`, `mock2-apply3.py`.

| Q | Topic | Key | New question | Verified by |
|---|---|---|---|---|
| 14 | Algebra (binomial) | a | Constant term of $(2x-1/x)^6$ = $-160$ | sympy expand |
| 20 | Algebra (LP) | b | Max $3x+4y$, $2x+y\le10$, $x+3y\le15$ = 25 | sympy vertex solve |
| 22 | Vector | a | Parallelogram area of $(2,-1,1)$, $(1,3,-2)$ = $5\sqrt3$ | sympy cross product |
| 23 | Vector | b | $\vec a\times(\vec b\times\vec c)=-9\hat i-9\hat k$ | sympy; distractor $(\vec a\times\vec b)\times\vec c$ computed |
| 31 | Calculus (differentiation) | d | $y=x^{\sin x}$, $y'(\pi)=-\ln\pi$ | sympy diff |
| 32 | Calculus (partial) | a | $z=e^{xy}$, $z_{xy}(1,1)=2e$ | sympy diff |
| 33 | Calculus (integration) | d | $\int x\cos2x\,dx=\tfrac12x\sin2x+\tfrac14\cos2x$ | sympy differentiation; all 3 distractors shown wrong |
| 45 | Trig & log | a | $\log_x64=3/2\Rightarrow x=16$ | sympy solve |
| 50 | Fourier series | c | Half-range sine series of $x(\pi-x)$: $8/(\pi n^3)$ for odd $n$, 0 for even | sympy integral |
| 53 | Circuits (coupled coils) | c | $L_1=4$, $L_2=9$ mH, $k=0.5$, series aiding = 19 mH | script |
| 60 | Electronics (BJT bias) | d | Divider bias, $V_{CE}=9.6$ V (base current neglected, as the stem states) | script |
| 63 | Electronics (MOSFET) | a | $g_m=2k(V_{GS}-V_t)=2$ mA/V | script |
| 64 | Electronics (555 timer) | a | Astable, $R_A=1$k, $R_B=10$k, $C=10$n: 6.86 kHz | script |
| 66 | Comp. arch (number systems) | d | $(3\mathrm{AF})_{16}=1657_8$ | Python `oct()` |
| 69 | Digital logic (flip-flops) | b | D→T conversion: $D=T\oplus Q$ | truth table in script |
| 81 | Communication (AM power) | c | Sideband share at $m=0.8$ = 24.2% | script |
| 93 | Discrete (logic) | b | $\neg(p\leftrightarrow q)\equiv p\leftrightarrow\neg q$ | truth table; other options fail |
| 94 | Discrete (quantifiers) | c | Over $\mathbb Z$: $\forall x\exists y\,(x+y=0)$ is the only true statement | finite-window check |
| 97 | Discrete (automata) | b | DFA for even #0s and odd #1s: 4 states | Myhill–Nerode brute-force class count = 4 |

Replacement choices I dropped because they turned out to exist already: $\int xe^{2x}$ (06-calculus), $x$ on $(0,2\pi)$ (09), JFET $I_{DSS}=12$ (11), fixed-bias 565 k (mock1), image frequency and antenna current (14), coplanar/perpendicular $\lambda$ and work done (05), $\sum1/\alpha$ cubic (mock1), $|\vec a\times\vec b|$ with $|a|=3$, $|b|=4$ (mock4), binary-weighted DAC (12-comp-arch Q97), and second-order Euler (06 Q30).

## 4. Left for the parent to decide
- KEEP items Q24, Q34, Q38 and Q51 share a template with chapter or mock1 questions (Q24's direction-derivative template also appears in mocks 3 and 4). Their data differ, so I kept them under the brief.
- New Q20 (LP) still has a fuzzy-text similarity of about 0.8 to 04-algebra Q88 and mock4 Q20. The constraints and objective are different, so this is template similarity only.

## 5. Final state
- `python3 tools/check.py mocks/mock2.tex`: PASS (100 questions)
- `tools/build_one.sh mocks/mock2.tex 18`: OK, 17 pages, 0 big overfull boxes
- Letter distribution (counted by `mock2-diff.py`): a 25, b 25, c 25, d 25; longest run 3
- `build/parts/mock2/STALE.txt` written
