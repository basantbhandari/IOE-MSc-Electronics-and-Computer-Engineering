# IOE M.Sc. entrance, Section A: year-tagged items in Scribd "SECTION A MSc Entrance MCQs"

Source: Scribd document 992722960, "SECTION A MSc Entrance MCQs", uploaded by Rashmi Mallik,
156 pages [@scribd_992722960]. Accessed 2026-11-27, no login. The text was read from Scribd's own
per-page text layer (`html.scribdassets.com/.../pages/N-*.jsonp`, all 156 pages). Page numbers
below are Scribd page numbers. Subscripts and superscripts were checked against the span
positions in that layer (for example, the `a` in item L4 sits about 48 px below the baseline, so it is
the base of the logarithm).

How reliable is it? Low. The document is a pasted chatbot conversation ("Just tell me", "If you want
next:", "Want next?"). It says itself, p. 85: "Actual exact past IOE MSc entrance papers aren't
publicly released online due to computer-based security, so most available are model sets created
by aspirants & coaching material." Its year tags read "Year-wise Pattern" (p. 112) and
"Pattern-Based" (p. 126). Treat the tags as **claimed / illustrative**, not as verified recalls of real papers.

Ligature glyphs that Scribd drops (ti, tt, fi, ff, ffi) have been restored in the stems below.
Nothing else was changed.

Syllabus labels follow README "Section A".

## Summary

| Tag (as printed) | Items | Topics |
|---|---|---|
| IOE MSc 2076 | 2 | Statistics and probability 1; Trigonometry and logarithm 1 |
| IOE MSc 2077 | 2 | Statistics and probability 1; Trigonometry and logarithm 1 |
| IOE MSc 2078 | 2 | Statistics and probability 1; Trigonometry and logarithm 1 |
| IOE MSc 2079 | 2 | Statistics and probability 1; Trigonometry and logarithm 1 |
| IOE MSc 2080 | 2 | Statistics and probability 1; Trigonometry and logarithm 1 |
| IOE MSc 2081 | 1 | Trigonometry and logarithm 1 |
| **Total tagged** | **11** | Statistics and probability 5; Trigonometry and logarithm 6; English 0 |

There are no English items with a year tag. None of the other Section A maths blocks (basic maths,
algebra, vectors, calculus, transforms) has a year tag either. The document also has a 2076 tag,
which is outside the 2077 to 2081 range given in the brief.

Disagreements with the source key:
- **L4 (IOE MSc 2079)**: $\log_a 8 = 3$ gives $a = 2$ (option A). The key says C ($1/2$), but $(1/2)^3 = 1/8$.
- **L6 (IOE MSc 2081)**: we agree with key A. Options B and C are also true log laws, but they are
  not the change-of-base formula, so "D. All" is wrong.
- Untagged U-C1 (see Part 2): the limit as printed is $-\infty$, not $1/2$.

Verification: a sympy script (scratch `~/.hermes/cache/scratch/scribd/verify.py`, run with the repo `.venv`) gave $a=2$; $x=\pm5$; $\log_{10}0.001=-3$; $x=3$ (the root $-2$ is
rejected); $\log_p q-\ln q/\ln p=0$; $P=0.2,\ 3/4,\ 0.4,\ 1/4$.

## Part 1: Year-tagged items (all of them)

The five probability items (pp. 112, "Solved IOE MSc Probability Questions (Year-wise Pattern)")
are printed as question and answer only. **They have no options.**

### P1. IOE MSc 2076 (p. 112)
- Stem: "Two events A and B are independent. If $P(A)=0.5$, $P(B)=0.4$ find $P(A\cap B)$."
- Options: none printed.
- Source answer: 0.2
- Checked: $0.5\times0.4=0.2$. **Agrees.**
- Syllabus: Elementary Statistics and Probability: independent events.

### P2. IOE MSc 2077 (p. 112)
- Stem: "Find probability of getting at least one head when two coins are tossed."
- Options: none printed.
- Source answer: 3/4
- Checked: $1-(1/2)^2=3/4$ (3 of the 4 outcomes HH, HT, TH, TT). **Agrees.**
- Syllabus: Elementary Statistics and Probability: classical probability / complement.

### P3. IOE MSc 2078 (p. 112)
- Stem: "If $P(A)=0.6$, find $P(\text{not }A)$."
- Options: none printed.
- Source answer: 0.4
- Checked: $1-0.6=0.4$. **Agrees.**
- Syllabus: Elementary Statistics and Probability: complementary events.

### P4. IOE MSc 2079 (p. 112)
- Stem: "A card drawn at random. Probability it is a spade."
- Options: none printed.
- Source answer: "13/52 = 1/4"
- Checked: $13/52=1/4$. **Agrees.**
- Syllabus: Elementary Statistics and Probability: classical probability (cards).

### P5. IOE MSc 2080 (p. 112)
- Stem: "Which condition defines independent events?"
- Options: none printed.
- Source answer: $P(A\cap B)=P(A)P(B)$
- Checked: this is the definition of independence. **Agrees.**
- Syllabus: Elementary Statistics and Probability: independent events.

The six logarithm items are on pp. 126 to 128, under "B. LOGARITHM - PAST IOE MSc MCQs
(Pattern-Based, Solved)". All are four-option MCQs.

### L1. IOE MSc 2076 (p. 126)
- Stem: "1. If $\log x = 2$, then $x$ ="
- Options: A. 10  B. 100  C. 2  D. 20
- Source answer: B
- Checked: common log, $x=10^2=100$ (B). **Agrees.**
- Syllabus: Elementary Trigonometry, Logarithm: logarithm (definition).

### L2. IOE MSc 2077 (p. 127)
- Stem: "2. $\log(x^2-9)=\log 16$. Find $x$."
- Options: A. $\pm5$  B. $\pm3$  C. 5  D. 3
- Source answer: A
- Checked: $x^2=25$, so $x=\pm5$. Both give $x^2-9=16>0$, so both are valid (A). **Agrees.**
- Syllabus: Elementary Trigonometry, Logarithm: log equations.

### L3. IOE MSc 2078 (p. 127)
- Stem: "3. Value of $\log 0.001$ is"
- Options: A. $-1$  B. $-2$  C. $-3$  D. 3
- Source answer: C
- Checked: $\log_{10}10^{-3}=-3$ (C). **Agrees.**
- Syllabus: Elementary Trigonometry, Logarithm: common logarithm.

### L4. IOE MSc 2079 (p. 127)
- Stem: "4. If $\log_a 8 = 3$, then $a$ ="
- Options: A. 2  B. 4  C. 1/2  D. 8
- Source answer: C
- Checked: $a^3=8$, so $a=2$ (**A**). **DISAGREES** with the key: $(1/2)^3=1/8\neq8$.
  The key would be right only if the stem were $\log_a(1/8)=3$ or $\log_a 8=-3$, and the stem does not say that.
- Syllabus: Elementary Trigonometry, Logarithm: logarithm (definition / base).

### L5. IOE MSc 2080 (p. 127)
- Stem: "5. If $\log x + \log(x-1) = \log 6$, then $x$ ="
- Options: A. 2  B. 3  C. $-2$  D. 6
- Source answer: B
- Checked: $x(x-1)=6$ gives $x=3$ or $x=-2$. The domain needs $x>1$, so $x=3$ (B). **Agrees.**
  Option C is the extraneous root, put there as a trap.
- Syllabus: Elementary Trigonometry, Logarithm: log equations.

### L6. IOE MSc 2081 (p. 128)
- Stem: "6. Change of base formula is"
- Options: A. $\log_a b = \dfrac{\log b}{\log a}$  B. $\log ab=\log a+\log b$
  C. $\log a^n = n\log a$  D. All
- Source answer: A
- Checked: only A is the change-of-base formula (sympy: $\log_p q-\ln q/\ln p=0$). B is the product
  law and C is the power law, both true but not change of base. **Agrees.** The answer turns on reading
  "change of base" strictly. "D. All" would only be right if the question were "Which are valid log laws?".
- Syllabus: Elementary Trigonometry, Logarithm: laws of logarithms.

## Part 2: Untagged items in sections labelled "past" or "previous"

These items have **no year tag**. They are listed because their section headings present them as
past or previous IOE MSc material. Most of the document's several hundred other MCQs are plain
practice or mock sets, such as "FULL MATHEMATICS MOCK TEST - 100 MCQs" and "30 Full-Length Mock MCQs".
They make no claim to be past questions and are left out. Two other "past"-style headings hold no
items: "TOP 50 IOE MSc REPEATED MCQs" (p. 140) is a list of 10 concept bullets, not MCQs, and
"10-Year IOE Vector Analysis Trend Qs (Modeled)" (p. 80) is a list of 10 topics, also not MCQs.

### U-E: "PREVIOUS IOE MSc ENGLISH - SOLVED PAPERS (Memory-based | Exam-accurate)" (pp. 30-37)
The document's own preface (p. 30) calls this "a reconstructed & solved version of Previous IOE
MSc English papers, prepared from recurring IOE patterns, memory-based questions, and official
syllabus alignment". No years are given.

**Paper-1.** Passage (p. 31): "Infrastructure development plays a vital role in economic growth.
However, poorly planned projects can lead to cost overruns, environmental degradation, and social
conflict. Therefore, engineers must adopt sustainable practices that consider long-term impacts
rather than immediate benefits."

| # | Stem (verbatim) | Options | Src | Checked | Syllabus |
|---|---|---|---|---|---|
| P1-1 | The main idea of the passage is: | A. Infrastructure always improves economy; B. Engineering projects are costly; C. Sustainable planning is essential in infrastructure; D. Economic growth causes conflict | C | C (the "Therefore" sentence states the thesis) | English: Critical reasoning, reading passage |
| P1-2 | Which of the following is an implied consequence of poor planning? | A. Higher efficiency; B. Social conflict; C. Faster completion; D. Improved environment | B | B (stated outright, not implied, but it is the only consistent option) | English: Critical reasoning, reading passage |
| P1-3 | The word "vital" most nearly means: | A. Minor; B. Essential; C. Temporary; D. Optional | B | B | English: Critical reasoning, reading passage (vocabulary in context) |
| P1-4 | The author's tone is: | A. Emotional; B. Critical; C. Analytical; D. Sarcastic | C | C (one could argue for B, since the passage warns against poor planning, but analytical fits best) | English: Critical reasoning, reading passage |
| P1-5 | Each of the candidates (A) have submitted (B) their application (C) on time (D). | A/B/C/D | B | B ("Each ... has submitted") | English: Error analysis |
| P1-6 | The report was discussed (A) in detail (B) by the committee (C) yesterday (D). | A/B/C/D (no "no error" option printed) | NO ERROR | No error. **Flag:** the item is defective, because the right answer is not among the printed options. | English: Error analysis |
| P1-7 | Engineer : Design :: Doctor : ? | A. Hospital; B. Patent; C. Diagnosis; D. Medicine | C | C (professional : core function) | English: Analogies |
| P1-8 | Fuel : Energy :: Food : ? | A. Hunger; B. Nutrition; C. Taste; D. Cooking | B | B (source : what it provides) | English: Analogies |
| P1-9 | The proposal was rejected due to its ______ analysis. | A. comprehensive; B. superficial; C. detailed; D. systematic | B | B (only negative word) | English: Text completion |
| P1-10 | The instructions were ______, leading to confusion. | A. clear; B. precise; C. ambiguous; D. explicit | C | C | English: Text completion |

**Paper-2.** Passage (p. 34): "Effective communication is a key component of professional success.
Technical expertise alone is insufficient if ideas cannot be conveyed clearly to stakeholders."

| # | Stem (verbatim) | Options | Src | Checked | Syllabus |
|---|---|---|---|---|---|
| P2-1 | The passage suggests that: | A. Communication replaces technical skill; B. Technical skill is unimportant; C. Communication complements technical skill; D. Stakeholders lack expertise | C | C | English: Critical reasoning, reading passage |
| P2-2 | The word "insufficient" means: | A. Adequate; B. Excessive; C. Incomplete; D. Efficient | C | C, as the best of the four. Strictly "insufficient" means "not enough", and "incomplete" is only an approximation. | English: Critical reasoning, reading passage (vocabulary in context) |
| P2-3 | The author would most likely agree that: | A. Communication is optional; B. Engineers should avoid stakeholders; C. Clear expression enhances effectiveness; D. Writing skills are irrelevant | C | C | English: Critical reasoning, reading passage |
| P2-4 | Tone of the passage: | A. Casual; B. Persuasive; C. Informative; D. Critical | C | C. B is arguable, since the passage makes a claim, but C fits best. | English: Critical reasoning, reading passage |
| P2-5 | The data (A) was collected (B) from various sources (C) carefully (D). | A/B/C/D | B ("Data -> plural -> were collected") | B under the strict-plural rule the key uses. **Flag:** "data was" as a mass noun is standard in modern usage, so this item is debatable. | English: Error analysis |
| P2-6 | He emphasized (A) on the importance (B) of quality assurance (C) practices (D). | A/B/C/D | B | Agrees: the error is "emphasized on", and the stray "on" is printed inside segment B. **Flag:** the segmentation is ambiguous, since the error is the verb plus preposition. | English: Error analysis |
| P2-7 | Cause : Effect :: Problem : ? | A. Reason; B. Issue; C. Solution; D. Event | C | C (the intended pairing). The relation is loose, because a solution is not an "effect" of a problem. | English: Analogies |
| P2-8 | Thesis : Research :: Verdict : ? | A. Law; B. Trial; C. Judgment; D. Court | B | B (outcome : process) | English: Analogies |
| P2-9 | Feasible means: | A. Risky; B. Possible; C. Costly; D. Rare | B | B | English: Text completion / sentence equivalence (vocabulary) |
| P2-10 | Obsolete is opposite of: | A. Old; B. Outdated; C. Modern; D. Ancient | C | C | English: Text completion / sentence equivalence (vocabulary) |

### U-V: "2. Previous IOE-Pattern MCQs" (vector analysis, pp. 77-78)

| # | Stem (verbatim) | Options | Src | Checked | Syllabus |
|---|---|---|---|---|---|
| IOE MCQ-1 | Which vector operation gives a scalar? | A. $\mathbf A\times\mathbf B$; B. $\nabla\times\mathbf A$; C. $\mathbf A\cdot\mathbf B$; D. $\nabla\phi$ | C | C | Vector Analysis: vector algebra (products) |
| IOE MCQ-2 | A vector field is conservative if: | A. $\nabla\cdot\mathbf A=0$; B. $\nabla\times\mathbf A=0$; C. $\nabla \mathbf A\neq0$; D. $\mathbf A\neq$ constant | B | B (on a simply connected domain) | Vector Analysis: vector calculus (curl) |
| IOE MCQ-3 | The physical interpretation of divergence is: | A. Rotation; B. Circulation; C. Flux density; D. Source or sink strength | D | D. **Flag:** C is close, since divergence is net outward flux per unit volume, so the item is slightly ambiguous. | Vector Analysis: vector calculus (divergence) |
| IOE MCQ-4 | If $\nabla\times\mathbf A\neq0$, the field is: | A. Solenoidal; B. Conservative; C. Rotational; D. Irrotational | C | C (the $\nabla$ glyph is missing in the text layer: "If $\times A\neq0$") | Vector Analysis: vector calculus (curl) |
| IOE MCQ-5 | Which identity is always zero? | A. $\nabla\cdot(\nabla\phi)$; B. $\nabla\times(\nabla\phi)$; C. $\nabla\phi$; D. $\nabla\times\mathbf A$ | B | B (sympy: curl grad $\phi=\mathbf 0$; div grad $\phi=\nabla^2\phi$, not 0 in general) | Vector Analysis: vector calculus (identities) |
| IOE MCQ-6 | The volume of parallelepiped formed by a, b, c is: | A. $\lvert a\times b\rvert$; B. $\lvert a\cdot b\rvert$; C. $\lvert a\cdot(b\times c)\rvert$; D. $\lvert a+b+c\rvert$ | C | C (check: a 1x2x3 box gives 6) | Vector Analysis: vector algebra (scalar triple product) |

### U-C: "PREVIOUS IOE TREND NUMERICALS (Solved)" (calculus, p. 97; no options printed)

| # | Stem (verbatim) | Src | Checked | Syllabus |
|---|---|---|---|---|
| U-C1 (Trend-1, Limit) | $\displaystyle\lim_{x\to0}\frac{e^x-\cos x-1}{x^2}$ "Use series -> answer = 1/2" | 1/2 | **DISAGREES.** As printed, the numerator tends to $-1$ (series $-1+x+x^2+\dots$), so the limit is $-\infty$. The key's 1/2 fits $\lim(e^x-x-1)/x^2=1/2$. The variant $(e^x-\cos x-x)/x^2$ gives 1. The stem was checked against the span layout. | Calculus: limits and continuity |
| U-C2 (Trend-2, Derivative) | If $y=x\ln x$: | $dy/dx=\ln x+1$ | Agrees | Calculus: ordinary differentiation |
| U-C3 (Trend-3, Definite Integral) | $\int_0^1(x^2+x)\,dx=$ | $5/6$ | Agrees ($1/3+1/2$) | Calculus: definite integration |
| U-C4 (Trend-4, ODE) | $\dfrac{dy}{dx}=2x\Rightarrow$ | $y=x^2+C$ | Agrees | Calculus: ordinary differential equations |

### U-P: "B. Past IOE MSc Probability MCQs (Pattern-based) (Repeated themes from IOE MSc exams)" (pp. 105-106)

| # | Stem (verbatim) | Options | Src | Checked | Syllabus |
|---|---|---|---|---|---|
| 11 | If two events A and B are mutually exclusive, then | A. $P(A\cap B)=1$; B. $P(A\cap B)=0$; C. $P(A\mid B)=P(A)$; D. $P(A)=P(B)$ | B | B | Elementary Statistics and Probability |
| 12 | If $P(A)=0.35$, $P(B)=0.45$ and $P(A\cap B)=0.15$, then $P(A\cup B)$ is | A. 0.65; B. 0.55; C. 0.95; D. 0.75 | A | A ($0.35+0.45-0.15=0.65$; the $\cup$ glyph is missing in the text layer) | Elementary Statistics and Probability |
| 13 | Bayes' theorem is applicable when | A. Events are mutually exclusive; B. Events are independent; C. Causes lead to an event; D. Probability is zero | C | C (an inverse "causes -> effect" setting) | Elementary Statistics and Probability |
| 14 | If events A and B are independent, then | A. $P(A\cap B)=P(A)+P(B)$; B. $P(A\cap B)=P(A)P(B)$; C. $P(A\mid B)=0$; D. $P(A)=P(B)$ | B | B | Elementary Statistics and Probability |
| 15 | A random variable X takes values 0 and 1 only. Then X is | A. Discrete; B. Continuous; C. Constant; D. Uniform | A | A | Elementary Statistics and Probability |

Untagged count: 20 English, 6 vector, 4 calculus, 5 probability, **35 in total**. Disagreements or flags:
U-C1 (wrong key); P1-6 (answer not among the options); P2-5, P2-6, MCQ-3 (debatable).

## Part 3: Search for other copies or sets of the same kind

- Uploader page `scribd.com/user/497736763/Rashmi-Mallik` [@scribd_mallik_user] lists 2 other
  documents. "MSC Broucers 2082" (992723845) [@scribd_992723845] is the official brochure and
  syllabus, with no MCQs. "Bhutkhel Chaur - Proposed Drainage" (992727995) is unrelated.
- Web searches run: scribd/studocu with "IOE MSc 2080" MCQ; "MSc entrance" IOE section A 2079 / 2080 / 2081;
  studocu IOE MSc entrance past questions; scribd "MSc Entrance" IOE MCQs pulchowk. The results were
  - (a) official IOE M.Sc. brochures and syllabi, 2073 to 2082 (Scribd 368753108, 485902063, 585372646,
    636451060, 827175658, 443580925, 312730498, 464317800; Studocu 105357650, 119025298,
    156031517, 154181457), with no past questions;
  - (b) **B.E./B.Arch.** (bachelor) entrance sets with years, for example Scribd 900738363 "Ioe Entrance
    Past Question 2080", 887889759 "... [IOE 2081]/[IOE 2079]" tags, and the BEATS model sets. These are
    the wrong exam level and were left out.
- **No other document was found that tags M.Sc. Section A items by year.** Scribd 992722960 is the only
  one. Other year-tagged MSc Section A recalls are on Avalon Space YouTube (see
  `research/yt-avalon-*.md`).
