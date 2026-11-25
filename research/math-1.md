# Research notes: Mathematics B, part 1 (Basic Mathematics, Algebra, Vector Analysis)

Scope: IOE (TU) M.Sc. entrance, Section A, Mathematics B, syllabus blocks 2.1-2.3 (17 of the 40 math questions). These are research notes only, not book text. Compiled 2026-11-25.

**Main caveat.** I found **no publicly available, verifiable IOE M.Sc. past (memory-based) math questions** for these topics. IOE does not publish its CBT papers. The Scribd compilation used below says the same thing on p.85: actual past IOE MSc papers "aren't publicly released online ... most available are model sets created by aspirants & coaching material". The closest real-format item is one coaching mock: BEA Thapathali's "Entrance Model Examination-1" (2074 BS). Every other question below comes from GATE or another non-IOE source and is labelled that way.

## Syllabus

Official text, from the IOE Entrance Examination Board Information Brochure 2081 B.S. (2025 A.D.), section 3.1.2, "Mathematics - B (For all except B-arch)", p.13 (<https://portal.tu.edu.np/downloads/2025_08_18_12_19_55.pdf>):

1. **Basic Mathematics [3]**: Sets and Functions; Two dimensional and three-dimensional Coordinate Geometry.
2. **Algebra [8]**: Polynomials; Complex numbers; Sequence and series; Permutation and combination; Equations and inequalities; Matrices and Determinants; Eigen values and Eigen vectors, Diagonalization of matrix; Linear Programming.
3. **Vector Analysis [6]**: Vector Algebra: Vectors and Scalars, product of two, three and four vectors, reciprocal system. Vector Calculus: Gradient, Curl and Divergence, line integral, surface integral and volume integral.

(The rest of Math B, out of scope here: Calculus [12], Elementary Statistics and Probability [3], Elementary Trigonometry and Logarithm [4], Transforms (Laplace, Fourier series) [4]. Total 40x1.)

Notes:
- Mathematics A (B.Arch) differs from B. A has Basic Math [4], Algebra [10] with no eigen/diagonalization, and Vector Analysis [6] with only grad/curl/div (no line, surface or volume integrals).
- Exam format: computer-based MCQ, 2 hours, 10% negative marking (brochure; also edusanjal and ioenotes). The brochure says Section-B depth is "that of B.E./B.Arch. level relevant courses offered by T.U."
- The 2081 brochure has **no sample or model questions**. I checked the full text. The 2074 brochure (pcampus) has none either.
- Older brochures (2073/2074, as quoted by ioenotes and edusanjal) described Section A as "45 questions of 50 marks". The 2081 format is 10 English + 40 Math.

Where the topics sit in the IOE B.E. curriculum (new syllabus, from subeshyadav.com.np's mirror of TU curricula):
- **Engineering Mathematics I (ENSH 101)**: plane analytic geometry (rotation and translation of axes, conics) and 3D geometry (lines, coplanar lines, shortest distance, sphere, cone, cylinder).
- **Engineering Mathematics II**:
  - Vector calculus: scalar and vector triple products, products of four vectors, grad, div, curl, line integrals and path independence, Green, surface integrals and flux, Gauss, Stokes.
  - Matrices: rank, linear dependence, Cayley-Hamilton, eigenvalues and eigenvectors, diagonalization, quadratic forms.
- Linear programming (graphical and simplex) was in the older Engineering Mathematics III. In the new curriculum it is in Numerical Methods / Optimization courses (not verified per programme).

## Found questions

Field legend: source / year / type / question / options / answer.
- **Types**:
  - coaching-model: Nepali coaching mock set for IOE M.Sc.
  - GATE: official IIT GATE paper, as reproduced by a PYQ site.
  - other: an unverified self-study compilation.
- **Wording**: GATE CS items are copied from the site's KaTeX source. ExamSIDE (GATE EC) and the BEA scan were transcribed from rendered images.
- **Answers**: "checked" means I re-derived the answer. I flag every answer-key error I found.

### 2.1 Sets and functions (3 found)

**Q1. Sets and functions**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+2.jpg, sheet Q1)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: Let A and B be two sets then $(A\cup B)'$ and $(A'\cap B)$ is equal to
- options: a) $A'$; b) $A$; c) $B'$; d) $\phi$
- answer: a) $A'$ (highlighted). Checked if "and" means $\cup$: $(A\cup B)'\cup(A'\cap B)=A'$. The scan's wording is ambiguous.
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

**Q2. p.46, Set theory MCQ 3**
- source: https://www.scribd.com/document/992722960/SECTION-A-MSc-Entrance-MCQs (p.46)
- year: undated (Scribd upload; no exam year)
- type: other
- question: If $n(A)=20$, $n(B)=15$, $n(A\cap B)=5$, then $n(A\cup B)=?$
- options: A) 30; B) 35; C) 20; D) 40
- answer: A (key; checked)
- note: Scribd upload of a self-study compilation (text and layout look like pasted chatbot output, e.g. p.46 says "If you want, I can provide ... Just tell me"). The PDF text layer drops ligatures (ti/fi/ft), so I restored those and wrote the math in LaTeX. Its "IOE-pattern" labels are the uploader's own, NOT verified past questions.

**Q3. p.47, Function MCQ 7**
- source: https://www.scribd.com/document/992722960/SECTION-A-MSc-Entrance-MCQs (p.47)
- year: undated (Scribd upload; no exam year)
- type: other
- question: If $f(x)=2x+3$, then $f^{-1}(x)=?$
- options: A) $\frac{x+3}{2}$; B) $\frac{x-3}{2}$; C) $2x-3$; D) $x-3$
- answer: B (key; checked)
- note: Scribd upload of a self-study compilation (text and layout look like pasted chatbot output, e.g. p.46 says "If you want, I can provide ... Just tell me"). The PDF text layer drops ligatures (ti/fi/ft), so I restored those and wrote the math in LaTeX. Its "IOE-pattern" labels are the uploader's own, NOT verified past questions.

### 2.1 2D and 3D coordinate geometry (2 found)

**Q4. 3D coordinate geometry**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+2.jpg, sheet Q2)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: The angle between two diagonal of a cube is
- options: a) $\sin^{-1}(\frac13)$; b) $\cos^{-1}(\frac13)$; c) $\sin^{-1}(\frac23)$; d) $\cos^{-1}(\frac23)$
- answer: b) $\cos^{-1}(1/3)$ (highlighted; checked)
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

**Q5. 2D coordinate geometry (conics)**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+2.jpg, sheet Q3)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: Eccentricity of the hyperbola is $(x-1)^2-4(y-3)^2=2$
- options: a) $\frac52$; b) $\frac{\sqrt5}{2}$; c) 2; d) $\frac32$
- answer: b) $\frac{\sqrt5}{2}$ (highlighted; checked: $a^2=2$, $b^2=\tfrac12$)
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

### 2.2 Polynomials, equations and inequalities (4 found)

**Q6. Equations and inequalities (modulus)**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+2.jpg, sheet Q7)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: The set of real value of X satisfying $||x-1|-1|\le 1$ is
- options: a) $[-1,3]$; b) $[0,2]$; c) $[-1,1]$; d) $[-2,2]$
- answer: a) $[-1,3]$ (highlighted; checked)
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

**Q7. Polynomials / quadratic roots**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+2.jpg, sheet Q8)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: For the equation $3x^2+px+3=0$, $p>0$ if one of the root is square of the other then $p$ is equal to
- options: a) $\frac13$; b) 1; c) 3; d) $\frac23$
- answer: c) 3 (highlighted; checked: roots $\omega,\omega^2$)
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

**Q8. p.60, Q4**
- source: https://www.scribd.com/document/992722960/SECTION-A-MSc-Entrance-MCQs (p.60)
- year: undated (Scribd upload; no exam year)
- type: other
- question: If the remainder when $P(m)$ is divided by $(m-1)$ is 3 and by $(m-2)$ is 5, then $P(m)$ divided by $(m-1)(m-2)$ has remainder:
- options: A. $3m+2$; B. $2m+1$; C. $m+1$; D. $5m-3$
- answer: B (key; checked)
- note: Scribd upload of a self-study compilation (text and layout look like pasted chatbot output, e.g. p.46 says "If you want, I can provide ... Just tell me"). The PDF text layer drops ligatures (ti/fi/ft), so I restored those and wrote the math in LaTeX. Its "IOE-pattern" labels are the uploader's own, NOT verified past questions.

**Q9. p.60, Q5**
- source: https://www.scribd.com/document/992722960/SECTION-A-MSc-Entrance-MCQs (p.60)
- year: undated (Scribd upload; no exam year)
- type: other
- question: How many real roots does $P(m)=m^3-3m+1$ have?
- options: A. 1; B. 2; C. 3; D. 0
- answer: C (key; checked by sign changes)
- note: Scribd upload of a self-study compilation (text and layout look like pasted chatbot output, e.g. p.46 says "If you want, I can provide ... Just tell me"). The PDF text layer drops ligatures (ti/fi/ft), so I restored those and wrote the math in LaTeX. Its "IOE-pattern" labels are the uploader's own, NOT verified past questions.

### 2.2 Complex numbers (1 found)

**Q10. Complex numbers (cube roots of unity)**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+2.jpg, sheet Q4)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: The value of $\frac{a+b\omega+c\omega^2}{b+c\omega+a\omega^2}+\frac{a+b\omega+c\omega^2}{c+a\omega+b\omega^2}$
- options: a) 1; b) $-1$; c) 2; d) $-2$
- answer: b) $-1$ (highlighted; checked: $\omega+\omega^2=-1$)
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

### 2.2 Sequence and series (1 found)

**Q11. Sequence and series (telescoping)**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+2.jpg, sheet Q5)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: The sum of series $\frac{1}{3\times7}+\frac{1}{7\times11}+\frac{1}{11\times15}+\cdots$
- options: a) $\frac13$; b) $\frac16$; c) $\frac19$; d) $\frac1{12}$
- answer: d) $\frac1{12}$ (highlighted; checked)
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

### 2.2 Permutation and combination (2 found)

**Q12. Permutation and combination**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+2.jpg, sheet Q6)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: In how many ways can five examination paper be arranged so that the physic and chemistry paper never come together
- options: a) 31; b) 48; c) 60; d) 72
- answer: d) 72 (highlighted; checked: $5!-2\cdot4!$)
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

**Q13. Permutation (circular)**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+2.jpg, sheet Q11)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: In how many ways 7 men and 7 women can be seated around a round table such that no two women can set together
- options: a) $(7!)^2$; b) $7!\times6!$; c) $(6!)^2$; d) $7!$
- answer: b) $7!\times6!$ (highlighted; checked)
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

### 2.2 Matrices, determinants, linear systems (7 found)

**Q14. Matrices (Hermitian / skew-Hermitian)**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+2.jpg, sheet Q9)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: The matrix $A=\begin{bmatrix}0 & 1-2i\\ -1-2i & 0\end{bmatrix}$, $(i=\sqrt{-1})$ is
- options: a) Symmetric; b) Skew symmetric; c) Hermitian; d) skew hermitian
- answer: d) skew Hermitian (highlighted; checked: $A^{\ast}=-A$)
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

**Q15. GATE CS 2026 Set 2, Q.62 (NAT (numerical answer type, no options))**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2026-set-2/q-62/
- year: 2026
- type: GATE
- question: The determinant of a $4 \times 4$ matrix $A$ is $3$ . The value of the determinant of $2A$ is ____________. (answer in integer)
- options: none (NAT)
- answer: 48 (official GATE key as quoted by the site)

**Q16. GATE CS 2025 Set 2, Q.14 (MCQ)**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2025-set-2/q-14/
- year: 2025
- type: GATE
- question: Let $L, M,$ and $N$ be non-singular matrices of order 3 satisfying the equations $L^2 = L^{-1}, \; M = L^8$ and $N = L^2$ . Which ONE of the following is the value of the determinant of $(M - N)$ ?
- options: (A) $0$; (B) $1$; (C) $2$; (D) $3$
- answer: A (official GATE key as quoted by the site)

**Q17. GATE CS 2015 Set 3, Q.43 (MCQ)**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2015-set-3/q-43/
- year: 2015
- type: GATE
- question: If the following system has non-trivial solution, $$\begin{aligned} p x + q y + r z & = 0 \\ q x + r y + p z & = 0 \\ r x + p y + q z & = 0 \end{aligned}$$ then which one of the following options is TRUE?
- options: (A) $p - q + r = 0$ or $p = q = -r$; (B) $p + q - r = 0$ or $p = -q = r$; (C) $p + q + r = 0$ or $p = q = r$; (D) $p - q + r = 0$ or $p = -q = -r$
- answer: C (official GATE key as quoted by the site)

**Q18. GATE CS 2014 Set 1, Q.14 (NAT (numerical answer type, no options))**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2014-set-1/q-14/
- year: 2014
- type: GATE
- question: Consider the following system of equations: $$3x + 2y = 1$$ $$4x + 7z = 1$$ $$x + y + z = 3$$ $$x - 2y + 7z = 0$$ The number of solutions for this system is __________________
- options: none (NAT)
- answer: 1 (official GATE key as quoted by the site)

**Q19. GATE CS 2014 Set 2, Q.14 (NAT (numerical answer type, no options))**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2014-set-2/q-14/
- year: 2014
- type: GATE
- question: If the matrix $A$ is such that $$A = \begin{bmatrix} 2 \\ -4 \\ 7 \end{bmatrix} \begin{bmatrix} 1 & 9 & 5 \end{bmatrix}$$ then the determinant of $A$ is equal to _____.
- options: none (NAT)
- answer: 0 (official GATE key as quoted by the site)

**Q20. GATE CS 2023, Q.18 (MCQ)**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2023/q-18/
- year: 2023
- type: GATE
- question: Let $$A = \begin{bmatrix} 1 & 2 & 3 & 4 \\ 4 & 1 & 2 & 3 \\ 3 & 4 & 1 & 2 \\ 2 & 3 & 4 & 1 \end{bmatrix}$$ and $$B = \begin{bmatrix} 3 & 4 & 1 & 2 \\ 4 & 1 & 2 & 3 \\ 1 & 2 & 3 & 4 \\ 2 & 3 & 4 & 1 \end{bmatrix}.$$ Let $\det(A)$ and $\det(B)$ denote the determinants of the matrices $A$ and $B$ , respectively. Which one of the options given below is TRUE?
- options: (A) $\det(A) = \det(B)$; (B) $\det(B) = -\det(A)$; (C) $\det(A) = 0$; (D) $\det(AB) = \det(A) + \det(B)$
- answer: B (official GATE key as quoted by the site)

### 2.2 Eigenvalues, eigenvectors, diagonalization (17 found)

**Q21. Eigenvalues**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+2.jpg, sheet Q10)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: Eigen value of the matrix $\begin{bmatrix}5&4\\1&2\end{bmatrix}$ are
- options: a) (5,2); b) 4,1; c) 1,6; d) $-1,-6$
- answer: c) 1, 6 (highlighted; checked: trace 7, det 6)
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

**Q22. GATE CS 2025 Set 1, Q.41 (MCQ)**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2025-set-1/q-41/
- year: 2025
- type: GATE
- question: Let $A$ be a $2 \times 2$ matrix as given. $$A = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$$ What are the eigenvalues of the matrix $A^{13}$ ?
- options: (A) $1, -1$; (B) $2\sqrt{2}, -2\sqrt{2}$; (C) $4\sqrt{2}, -4\sqrt{2}$; (D) $64\sqrt{2}, -64\sqrt{2}$
- answer: D (official GATE key as quoted by the site)

**Q23. GATE CS 2024 Set 1, Q.12 (MCQ)**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2024-set-1/q-12/
- year: 2024
- type: GATE
- question: The product of all eigenvalues of the matrix $\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{bmatrix}$ is
- options: (A) $-1$; (B) $0$; (C) $1$; (D) $2$
- answer: B (official GATE key as quoted by the site)

**Q24. GATE CS 2021 Set 1, Q.62 (NAT (numerical answer type, no options))**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2021-set-1/q-62/
- year: 2021
- type: GATE
- question: Consider the following matrix. $$\begin{pmatrix} 0 & 1 & 1 & 1 \\ 1 & 0 & 1 & 1 \\ 1 & 1 & 0 & 1 \\ 1 & 1 & 1 & 0 \end{pmatrix}$$ The largest eigenvalue of the above matrix is __________
- options: none (NAT)
- answer: 3 (official GATE key as quoted by the site)

**Q25. GATE CS 2019, Q.54 (NAT (numerical answer type, no options))**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2019/q-54/
- year: 2019
- type: GATE
- question: Consider the following matrix: $$R = \begin{bmatrix} 1 & 2 & 4 & 8 \\ 1 & 3 & 9 & 27 \\ 1 & 4 & 16 & 64 \\ 1 & 5 & 25 & 125 \end{bmatrix}$$ The absolute value of the product of Eigen values of $R$ is ________.
- options: none (NAT)
- answer: 12 (official GATE key as quoted by the site)

**Q26. GATE CS 2017 Set 2, Q.52 (NAT (numerical answer type, no options))**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2017-set-2/q-52/
- year: 2017
- type: GATE
- question: If the characteristic polynomial of a $3 \times 3$ matrix $M$ over $\mathbb{R}$ (the set of real numbers) is $\lambda^3 - 4\lambda^2 + a\lambda + 30$ , $a \in \mathbb{R}$ , and one eigenvalue of $M$ is 2, then the largest among the absolute values of the eigenvalues of $M$ is
- options: none (NAT)
- answer: 5 (official GATE key as quoted by the site)

**Q27. GATE CS 2016 Set 1, Q.15 (NAT (numerical answer type, no options))**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2016-set-1/q-15/
- year: 2016
- type: GATE
- question: Two eigenvalues of a $3 \times 3$ real matrix $P$ are $(2 + \sqrt{-1})$ and $3$ . The determinant of $P$ is _____.
- options: none (NAT)
- answer: 15 (official GATE key as quoted by the site)

**Q28. GATE CS 2016 Set 2, Q.16 (NAT (numerical answer type, no options))**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2016-set-2/q-16/
- year: 2016
- type: GATE
- question: Suppose that the eigenvalues of matrix $A$ are 1, 2, 4. The determinant of $(A^{-1})^T$ is ________.
- options: none (NAT)
- answer: 0.124 to 0.126 (official GATE key as quoted by the site)

**Q29. GATE CS 2015 Set 1, Q.46 (MCQ)**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2015-set-1/q-46/
- year: 2015
- type: GATE
- question: Consider the following $2 \times 2$ matrix $A$ where two elements are unknown and are marked by $a$ and $b$ . The eigenvalues of this matrix are $-1$ and $7$ . What are the values of $a$ and $b$ ? $$A = \begin{pmatrix} 1 & 4 \\ b & a \end{pmatrix}$$
- options: (A) $a = 6, b = 4$; (B) $a = 4, b = 6$; (C) $a = 3, b = 5$; (D) $a = 5, b = 3$
- answer: D (official GATE key as quoted by the site)

**Q30. GATE CS 2015 Set 2, Q.15 (NAT (numerical answer type, no options))**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2015-set-2/q-15/
- year: 2015
- type: GATE
- question: The larger of the two eigenvalues of the matrix $\begin{bmatrix} 4 & 5 \\ 2 & 1 \end{bmatrix}$ is _____.
- options: none (NAT)
- answer: 6 (official GATE key as quoted by the site)

**Q31. GATE CS 2015 Set 3, Q.25 (MCQ)**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2015-set-3/q-25/
- year: 2015
- type: GATE
- question: In the given matrix $$\begin{bmatrix} 1 & -1 & 2 \\ 0 & 1 & 0 \\ 1 & 2 & 1 \end{bmatrix}$$ one of the eigenvalues is 1. The eigenvectors corresponding to the eigenvalue 1 are
- options: (A) $\{\alpha(4, 2, 1) \mid \alpha \ne 0, \alpha \in \mathbb{R}\}$; (B) $\{\alpha(-4, 2, 1) \mid \alpha \ne 0, \alpha \in \mathbb{R}\}$; (C) $\{\alpha(\sqrt{2}, 0, 1) \mid \alpha \ne 0, \alpha \in \mathbb{R}\}$; (D) $\{\alpha(-\sqrt{2}, 0, 1) \mid \alpha \ne 0, \alpha \in \mathbb{R}\}$
- answer: B (official GATE key as quoted by the site)

**Q32. GATE CS 2014 Set 1, Q.15 (NAT (numerical answer type, no options))**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2014-set-1/q-15/
- year: 2014
- type: GATE
- question: The value of the dot product of the eigenvectors corresponding to any pair of different eigenvalues of a 4-by-4 symmetric positive definite matrix is _____________________.
- options: none (NAT)
- answer: 0 (official GATE key as quoted by the site)

**Q33. GATE CS 2014 Set 3, Q.14 (MCQ)**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2014-set-3/q-14/
- year: 2014
- type: GATE
- question: Which one of the following statements is TRUE about every $n \times n$ matrix with only real eigenvalues?
- options: (A) If the trace of the matrix is positive and the determinant of the matrix is negative, at least one of its eigenvalues is negative.; (B) If the trace of the matrix is positive, all its eigenvalues are positive.; (C) If the determinant of the matrix is positive, all its eigenvalues are positive.; (D) If the product of the trace and determinant of the matrix is positive, all its eigenvalues are positive.
- answer: A (official GATE key as quoted by the site)

**Q34. GATE CS 2012, Q.11 (MCQ)**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2012/q-11/
- year: 2012
- type: GATE
- question: Let $A$ be the $2 \times 2$ matrix with elements $a_{11} = a_{12} = a_{21} = +1$ and $a_{22} = -1$ . Then the eigenvalues of the matrix $A^{19}$ are
- options: (A) 1024 and $-1024$; (B) $1024\sqrt{2}$ and $-1024\sqrt{2}$; (C) $4\sqrt{2}$ and $-4\sqrt{2}$; (D) $512\sqrt{2}$ and $-512\sqrt{2}$
- answer: D (official GATE key as quoted by the site)

**Q35. GATE CS 2011, Q.40 (MCQ)**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2011/q-40/
- year: 2011
- type: GATE
- question: Consider the matrix as given below. $$\begin{bmatrix} 1 & 2 & 3 \\ 0 & 4 & 7 \\ 0 & 0 & 3 \end{bmatrix}$$ Which one of the following options provides the CORRECT values of the eigenvalues of the matrix?
- options: (A) 1, 4, 3; (B) 3, 7, 3; (C) 7, 3, 2; (D) 1, 2, 3
- answer: A (official GATE key as quoted by the site)

**Q36. GATE CS 2026 Set 1, Q.13 (MCQ)**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2026-set-1/q-13/
- year: 2026
- type: GATE
- question: For $n > 1$ , the maximum multiplicity of any eigenvalue of an $n \times n$ matrix with elements from $\mathbb{R}$ is
- options: (A) $n$; (B) $n-1$; (C) $1$; (D) $n+1$
- answer: A (official GATE key as quoted by the site)

**Q37. GATE CS 2018, Q.27 (NAT (numerical answer type, no options))**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2018/q-27/
- year: 2018
- type: GATE
- question: Consider a matrix $A = u v^T$ where $u = \begin{pmatrix} 1 \\ 2 \end{pmatrix}, v = \begin{pmatrix} 1 \\ 1 \end{pmatrix}$ . Note that $v^T$ denotes the transpose of $v$ . The largest eigenvalue of $A$ is _____.
- options: none (NAT)
- answer: 3 (official GATE key as quoted by the site)

### 2.2 Linear programming (0 found)

No MCQ found for this subtopic in any IOE MSc, coaching, GATE or NEC source I could access. The Scribd compilation (p.71) only has a trivial example: "Maximize Z = 3x+2y, s.t x+y <= 4, x>=0, y>=0. Z at (x=0,y=4)?" (A 6, B 8, C 4, D 12; key B). I did not count it. GATE EC, EE and CS do not test LP.

### 2.3 Vector algebra (products, triple products, reciprocal system) (9 found)

**Q38. Vector algebra (scalar triple product)**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+2.jpg, sheet Q12)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: If $\vec a$ and $\vec b$ are unit such that $[\vec a\ \vec b\ \vec a\times\vec b]=\frac14$ (angle between $\vec a$ and $\vec b$ is asked; the scan omits the word)
- options: a) $\frac\pi3$; b) $\frac\pi4$; c) $\frac\pi6$; d) $\frac\pi2$
- answer: c) $\frac\pi6$ (highlighted; checked: $|\vec a\times\vec b|^2=\sin^2\theta=\tfrac14$)
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

**Q39. Vector algebra (vector triple product)**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+2.jpg, sheet Q13)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: $\hat i\times(\vec a\times\hat i)+\hat j\times(\vec a\times\hat j)+\hat k\times(\vec a\times\hat k)=\ldots$
- options: a) $3\vec a$; b) $2\vec a$; c) $\vec a$; d) $-2\vec a$
- answer: b) $2\vec a$ (highlighted; checked)
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

**Q40. Vector algebra (reciprocal system)**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+1.jpg, sheet Q16)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: If $\vec a,\vec b,\vec c$ and $\vec a',\vec b',\vec c'$ are reciprocal system of vectors then $(\vec a+\vec b)\cdot\vec a'+(\vec b+\vec c)\cdot\vec b'+(\vec c+\vec a)\cdot\vec a'$
- options: a) 0; b) 1; c) 2; d) 3
- answer: d) 3 (highlighted; checked: each bracket contributes $\vec x\cdot\vec x'=1$; cross terms vanish).
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

**Q41. GATE CS 2017 Set 1, Q.30 (MCQ)**
- source: https://static.gatecsmastery.com/pyq/gate-cs-2017-set-1/q-30/
- year: 2017
- type: GATE
- question: Let $u$ and $v$ be two vectors in $\mathbb{R}^2$ whose Euclidean norms satisfy $\|u\| = 2 \|v\|$ . What is the value of $\alpha$ such that $w = u + \alpha v$ bisects the angle between $u$ and $v$ ?
- options: (A) 2; (B) 1/2; (C) 1; (D) -1/2
- answer: A (official GATE key as quoted by the site)

**Q42. p.81, Q4**
- source: https://www.scribd.com/document/992722960/SECTION-A-MSc-Entrance-MCQs (p.81)
- year: undated (Scribd upload; no exam year)
- type: other
- question: A unit vector in the direction of $3i-6j+2k$ is:
- options: A) $\frac37 i-\frac67 j+\frac27 k$; B) $\frac35 i-\frac65 j+\frac25 k$; C) $i-2j+k$; D) $\frac27 i-\frac37 j+\frac17 k$
- answer: A (key; checked)
- note: Scribd upload of a self-study compilation (text and layout look like pasted chatbot output, e.g. p.46 says "If you want, I can provide ... Just tell me"). The PDF text layer drops ligatures (ti/fi/ft), so I restored those and wrote the math in LaTeX. Its "IOE-pattern" labels are the uploader's own, NOT verified past questions.

**Q43. p.81, Q6**
- source: https://www.scribd.com/document/992722960/SECTION-A-MSc-Entrance-MCQs (p.81)
- year: undated (Scribd upload; no exam year)
- type: other
- question: $A\times(B\times C)=$
- options: A) $(A\cdot B)C-(A\cdot C)B$; B) $(A\cdot C)B-(A\cdot B)C$; C) 0; D) Scalar
- answer: The key on p.84 says A, which is WRONG. The correct answer is B (BAC-CAB), and the same document says B on p.73.
- note: Scribd upload of a self-study compilation (text and layout look like pasted chatbot output, e.g. p.46 says "If you want, I can provide ... Just tell me"). The PDF text layer drops ligatures (ti/fi/ft), so I restored those and wrote the math in LaTeX. Its "IOE-pattern" labels are the uploader's own, NOT verified past questions.

**Q44. p.82, Q11**
- source: https://www.scribd.com/document/992722960/SECTION-A-MSc-Entrance-MCQs (p.82)
- year: undated (Scribd upload; no exam year)
- type: other
- question: For non-coplanar vectors a, b, c, the reciprocal of a:
- options: A) $b\times c/(a\cdot(b\times c))$; B) $a\times b/(b\cdot c)$; C) $a\times c/(b\cdot(a\times c))$; D) None
- answer: A (key; checked)
- note: Scribd upload of a self-study compilation (text and layout look like pasted chatbot output, e.g. p.46 says "If you want, I can provide ... Just tell me"). The PDF text layer drops ligatures (ti/fi/ft), so I restored those and wrote the math in LaTeX. Its "IOE-pattern" labels are the uploader's own, NOT verified past questions.

**Q45. p.83, Q16**
- source: https://www.scribd.com/document/992722960/SECTION-A-MSc-Entrance-MCQs (p.83)
- year: undated (Scribd upload; no exam year)
- type: other
- question: If $A=(1,-2,1)$, $B=(2,1,3)$, $C=(-1,0,2)$, then $A\cdot(B\times C)=$
- options: A) 0; B) 8; C) $-8$; D) 6
- answer: The key says C ($-8$), which is WRONG. By my own computation $B\times C=(2,-7,1)$, so $A\cdot(B\times C)=17$ and no option is correct.
- note: Scribd upload of a self-study compilation (text and layout look like pasted chatbot output, e.g. p.46 says "If you want, I can provide ... Just tell me"). The PDF text layer drops ligatures (ti/fi/ft), so I restored those and wrote the math in LaTeX. Its "IOE-pattern" labels are the uploader's own, NOT verified past questions.

**Q46. p.83, Q19**
- source: https://www.scribd.com/document/992722960/SECTION-A-MSc-Entrance-MCQs (p.83)
- year: undated (Scribd upload; no exam year)
- type: other
- question: Direction cosines of vector $i+2j+2k$ are:
- options: A) (1/3,2/3,2/3); B) (1/7,2/7,2/7); C) $(\sqrt3/3,\sqrt3/3,\sqrt3/3)$; D) (1/5,2/5,2/5)
- answer: A (key; checked)
- note: Scribd upload of a self-study compilation (text and layout look like pasted chatbot output, e.g. p.46 says "If you want, I can provide ... Just tell me"). The PDF text layer drops ligatures (ti/fi/ft), so I restored those and wrote the math in LaTeX. Its "IOE-pattern" labels are the uploader's own, NOT verified past questions.

### 2.3 Vector calculus (grad, div, curl, line/surface/volume integrals) (11 found)

**Q47. Vector calculus (divergence / solenoidal)**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+2.jpg, sheet Q14)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: If $\vec v=(x+3y)\hat i+(y-2z)\hat j+(x+az)\hat k$ is sollnoidal then a =
- options: a) 0; b) 1; c) 2; d) $-2$
- answer: d) $-2$ (highlighted; checked)
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

**Q48. Vector calculus (Gauss divergence theorem)**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+1.jpg, sheet Q15)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: If $\vec F=x\hat i+y\hat j+z\hat k$; S is the surface of the sphere $x^2+y^2+z^2=9$ then $\iint_S \vec F\cdot\hat n\,ds=\ldots$
- options: a) $\pi$; b) $108\pi$; c) $36\pi$; d) $9\pi$
- answer: b) $108\pi$ (highlighted; checked: $3\cdot\tfrac43\pi\cdot27$)
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

**Q49. Vector calculus (div curl)**
- source: https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html (image Model+1.jpg, sheet Q17)
- year: 2074 BS (Falgun 2074 BS, about Feb 2018)
- type: coaching-model
- question: If $\vec F=(x+y+1)\hat j+(x-y)\hat k$ then div $(\mathrm{curl}\,\vec F)=\ldots$
- options: a) 1; b) $-1$; c) 2; d) 0
- answer: d) 0 (highlighted; checked: identity)
- note: Transcribed from the scanned image. The sheet is headed TU-IOE but is watermarked BEA Thapathali (Lok Sewa Preparation Classes), so it is a coaching mock.

**Q50. GATE ECE 2013, 1 mark, MCQ**
- source: https://questions.examside.com/past-years/gate/question/the-divergence-of-the-vector-field-overrightarrow-a-xwidehat-gate-ece-2013-marks-2-xcdh1w0pguyefgu8.htm
- year: 2013
- type: GATE
- question: The divergence of the vector field $\overrightarrow{A}=x\widehat{a}_x+y\widehat{a}_y+z\widehat{a}_z$ is
- options: (A) 0; (B) 1/3; (C) 1; (D) 3
- answer: (D) 3 (from ExamSIDE's explanation)
- note: Math rendered as SVG on ExamSIDE. Transcribed from a browser screenshot of the rendered question.

**Q51. GATE ECE 2011, 1 mark, MCQ**
- source: https://questions.examside.com/past-years/gate/question/consider-a-closed-surface-s-surrounding-a-volume-v-if-overri-gate-ece-2011-marks-1-gfk2ro7vpuhivjw3.htm
- year: 2011
- type: GATE
- question: Consider a closed surface $S$ surrounding a volume $V$. If $\vec r$ is the position vector of a point inside $S$, with $\hat n$ the unit normal on $S$, the value of the integral $\oiint_S 5\vec r\cdot\hat n\,dS$ is
- options: (A) $3V$; (B) $5V$; (C) $10V$; (D) $15V$
- answer: (D) $15V$ (from ExamSIDE's explanation)
- note: Math rendered as SVG on ExamSIDE. Transcribed from a browser screenshot of the rendered question.

**Q52. GATE ECE 2005, 1 mark, MCQ**
- source: https://questions.examside.com/past-years/gate/question/nabla-times-left-nabla-times-p-right-where-p-is-a-vector-is-gate-ece-2005-marks-1-nhpxcjdq4f1wir8u.htm
- year: 2005
- type: GATE
- question: $\nabla\times(\nabla\times P)$ where $P$ is a vector is equal to
- options: (A) $P\times\nabla\times P\to\nabla^2P$; (B) $\nabla^2P+\nabla(\nabla.P)$; (C) $\nabla^2P+(\nabla\times P)$; (D) $\nabla(\nabla.P)\to\nabla^2P$
- answer: (D). ExamSIDE's explanation says the arrow $\to$ in the options "denotes the minus sign", so (D) means $\nabla(\nabla\cdot P)-\nabla^2P$. (from ExamSIDE's explanation)
- note: Math rendered as SVG on ExamSIDE. Transcribed from a browser screenshot of the rendered question.

**Q53. GATE ECE 2017 Set 2, 2 marks, MCQ**
- source: https://questions.examside.com/past-years/gate/question/if-the-vector-function-overrightarrow-f-widehat-axleft-3y-k1-gate-ece-2017-set-1-marks-2-qkkdwczxoixowwlb.htm
- year: 2017
- type: GATE
- question: If the vector function $\vec F=\hat a_x(3y-k_1z)+\hat a_y(k_2x-2z)-\hat a_z(k_3y+z)$ is irrotational, then the values of the constants $k_1$, $k_2$ and $k_3$, respectively, are
- options: (A) $0.3,\ -2.5,\ 0.5$; (B) $0.0,\ 3.0,\ 2.0$; (C) $0.3,\ 0.33,\ 0.5$; (D) $4.0,\ 3.0,\ 2.0$
- answer: (B) (from ExamSIDE's explanation)
- note: Math rendered as SVG on ExamSIDE. Transcribed from a browser screenshot of the rendered question.

**Q54. GATE ECE 2015 Set 1, 2 marks, MCQ**
- source: https://questions.examside.com/past-years/gate/question/a-vector-overrightarrow-p-is-given-by-overrightarrow-p-x3yov-gate-ece-2015-set-1-marks-1-9f75epxju75yxozk.htm
- year: 2015
- type: GATE
- question: A vector $\overrightarrow{P}$ is given by $\overrightarrow{P}=x^3y\,\overrightarrow{a}_x-x^2y^2\,\overrightarrow{a}_y-x^2yz\,\overrightarrow{a}_z$. Which one of the following statements is TRUE?
- options: (A) $\overrightarrow{P}$ is solenoidal, but not irrotational; (B) $\overrightarrow{P}$ is irrotational, but not solenoidal; (C) $\overrightarrow{P}$ is neither solenoidal nor irrotational; (D) $\overrightarrow{P}$ is both solenoidal and irrotational
- answer: (A) (from ExamSIDE's explanation)
- note: Math rendered as SVG on ExamSIDE. Transcribed from a browser screenshot of the rendered question.

**Q55. GATE ECE 2012, 2 marks, MCQ**
- source: https://questions.examside.com/past-years/gate/question/the-direction-of-vector-a-is-radially-outward-from-the-origi-gate-ece-2012-marks-2-trpzgvlgzqzo0yq6.htm
- year: 2012
- type: GATE
- question: The direction of vector $A$ is radially outward from the origin, with $|A|=K r^n$ where $r^2=x^2+y^2+z^2$ and $K$ is constant. The value of $n$ for which $\nabla.A=0$ is
- options: (A) $-2$; (B) 2; (C) 1; (D) 0
- answer: (A) $n=-2$ (from ExamSIDE's explanation)
- note: Math rendered as SVG on ExamSIDE. Transcribed from a browser screenshot of the rendered question.

**Q56. p.83, Q14**
- source: https://www.scribd.com/document/992722960/SECTION-A-MSc-Entrance-MCQs (p.83)
- year: undated (Scribd upload; no exam year)
- type: other
- question: A field with $\nabla\times F\ne0$ and $\nabla\cdot F=0$ is:
- options: A) Irrotational, Solenoidal; B) Rotational, Solenoidal; C) Rotational, Divergent; D) Conservative
- answer: B (key; checked)
- note: Scribd upload of a self-study compilation (text and layout look like pasted chatbot output, e.g. p.46 says "If you want, I can provide ... Just tell me"). The PDF text layer drops ligatures (ti/fi/ft), so I restored those and wrote the math in LaTeX. Its "IOE-pattern" labels are the uploader's own, NOT verified past questions.

**Q57. p.84, Q20**
- source: https://www.scribd.com/document/992722960/SECTION-A-MSc-Entrance-MCQs (p.84)
- year: undated (Scribd upload; no exam year)
- type: other
- question: If $F=(x^2,y^2,z^2)$, $\nabla\times F=$
- options: A) 0; B) $i-j+k$; C) $(2x,2y,2z)$; D) (1,1,1)
- answer: A (key; checked)
- note: Scribd upload of a self-study compilation (text and layout look like pasted chatbot output, e.g. p.46 says "If you want, I can provide ... Just tell me"). The PDF text layer drops ligatures (ti/fi/ft), so I restored those and wrote the math in LaTeX. Its "IOE-pattern" labels are the uploader's own, NOT verified past questions.

## High-yield formulas & tricks

These are standard results (my own summary, not quoted from any source), ordered by syllabus item.

**Sets and functions**
- $n(A\cup B)=n(A)+n(B)-n(A\cap B)$.
- $n(A\cup B\cup C)=\sum n(A)-\sum n(A\cap B)+n(A\cap B\cap C)$.
- De Morgan: $(A\cup B)'=A'\cap B'$.
- Absorption-type simplifications (e.g. Q1: $(A\cup B)'\cup(A'\cap B)=A'$).
- A set with $n$ elements has $2^n$ subsets.
- Counting functions from $|A|=m$ to $|B|=n$: there are $n^m$ functions, and $n!/(n-m)!$ injections when $m\le n$.
- $f^{-1}$ exists iff $f$ is bijective. To find it, swap $x,y$ and solve.
- Composition is not commutative.

**2D geometry**
- For $\frac{x^2}{a^2}\pm\frac{y^2}{b^2}=1$: $e=\sqrt{1\mp b^2/a^2}$ (ellipse / hyperbola). Normalise the RHS to 1 first, as in Q3.
- Parabola $y^2=4ax$: focus $(a,0)$, latus rectum $4a$.
- Rotating the axes by $\theta$: $x=x'\cos\theta-y'\sin\theta$, $y=x'\sin\theta+y'\cos\theta$. To remove the $xy$ term, use $\tan2\theta=\frac{2h}{a-b}$.
- $ax^2+2hxy+by^2+2gx+2fy+c=0$ is a pair of lines iff $\Delta=abc+2fgh-af^2-bg^2-ch^2=0$.
  - With $\Delta\ne0$, it is an ellipse, parabola or hyperbola when $h^2<ab$, $=ab$ or $>ab$.

**3D geometry**
- Direction cosines: $l^2+m^2+n^2=1$.
- Angle between two lines: $\cos\theta=|l_1l_2+m_1m_2+n_1n_2|$.
- Angle between two diagonals of a cube: $\cos^{-1}(1/3)$. Between a diagonal and an edge: $\cos^{-1}(1/\sqrt3)$.
- Distance from a point to a plane: $\frac{|ax_1+by_1+cz_1+d|}{\sqrt{a^2+b^2+c^2}}$.
- Shortest distance between skew lines: $\frac{|(\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)|}{|\vec b_1\times\vec b_2|}$.
- Two lines are coplanar iff $[\vec a_2-\vec a_1,\ \vec b_1,\ \vec b_2]=0$.
- Sphere $x^2+y^2+z^2+2ux+2vy+2wz+d=0$: centre $(-u,-v,-w)$, radius $\sqrt{u^2+v^2+w^2-d}$.

**Polynomials, equations and inequalities**
- Vieta: $\sum\alpha=-b/a$, $\sum\alpha\beta=c/a$, $\alpha\beta\gamma=-d/a$.
- Remainder theorem: the remainder of $P(x)$ divided by $(x-a)$ is $P(a)$. Dividing by a quadratic leaves a linear remainder $Ax+B$; fit it from two values.
- "One root is the square of the other" means $\alpha\cdot\alpha^2=c/a$. Try $\alpha=1,\omega,\omega^2$ (Q8).
- Count real roots of a cubic from sign changes or from the discriminant.
- $|x-a|<b\iff a-b<x<a+b$. For nested moduli, peel from the outside (Q7).
- AM $\ge$ GM $\ge$ HM.

**Complex numbers**
- $|z_1z_2|=|z_1||z_2|$ and $\arg(z_1z_2)=\arg z_1+\arg z_2$.
- De Moivre: $(\cos\theta+i\sin\theta)^n=\cos n\theta+i\sin n\theta$.
- Cube roots of unity: $1+\omega+\omega^2=0$ and $\omega^3=1$. Cyclic shifts of $a+b\omega+c\omega^2$ differ by factors of $\omega$ (Q4).
- The $n$-th roots of unity sum to 0.

**Sequence and series**
- AP: $S_n=\frac n2[2a+(n-1)d]$.
- GP: $S_\infty=\frac{a}{1-r}$ for $|r|<1$.
- $\sum k=\frac{n(n+1)}2$, $\sum k^2=\frac{n(n+1)(2n+1)}6$, $\sum k^3=\left(\frac{n(n+1)}2\right)^2$.
- Telescoping (Q5): $\frac{1}{(a+kd)(a+(k+1)d)}=\frac1d\left(\frac1{a+kd}-\frac1{a+(k+1)d}\right)$.
- AGP: $S_\infty=\frac{a}{1-r}+\frac{dr}{(1-r)^2}$.
- Standard series: $\ln(1+x)$, $e^x$.

**Permutation and combination**
- $^nP_r=\frac{n!}{(n-r)!}$ and $^nC_r=\frac{n!}{r!(n-r)!}$.
- Circular arrangements: $(n-1)!$.
- Alternating seating at a round table (Q11): $(n-1)!\,n!$.
- "Never together" = total − together, e.g. $5!-2\cdot4!$ (Q6).
- Gap method for non-adjacent items.
- Identical objects: $\frac{n!}{p!q!}$.
- Distributing $n$ identical items into $r$ boxes: $\binom{n+r-1}{r-1}$.

**Matrices and determinants**
- $\det(kA)=k^n\det A$ (GATE 2026: $\det(2A)=2^4\cdot3=48$).
- $\det(A^{-1})=1/\det A$, $\det A^T=\det A$, $\det(\operatorname{adj}A)=(\det A)^{n-1}$.
- Swapping two rows flips the sign of the determinant (GATE 2023, 2024).
- A rank-1 matrix $uv^T$ of size $n\ge2$ has determinant 0.
- A homogeneous system $AX=0$ has a non-trivial solution iff $\det A=0$. For circulant-type systems this means $p+q+r=0$ or $p=q=r$, from $p^3+q^3+r^3-3pqr$.
- Rank and consistency: $\rho(A)=\rho([A|b])=n$ gives a unique solution; $\rho(A)=\rho([A|b])<n$ gives infinitely many; $\rho(A)\ne\rho([A|b])$ gives none.
- Hermitian: $A^\ast=A$. Skew-Hermitian: $A^\ast=-A$ (Q9). Orthogonal: $AA^T=I$. Unitary: $AA^\ast=I$.

**Eigenvalues, eigenvectors and diagonalization** (the most-tested algebra area in GATE)
- $\sum\lambda_i=\operatorname{tr}A$ and $\prod\lambda_i=\det A$. For a 2x2 matrix, $\lambda^2-(\operatorname{tr})\lambda+\det=0$.
- Triangular or diagonal matrix: the eigenvalues are the diagonal entries (GATE 2011).
- $A^k$, $A^{-1}$, $kA$ and $A+cI$ have eigenvalues $\lambda^k$, $1/\lambda$, $k\lambda$ and $\lambda+c$.
  - $A^2=2I$ for $\begin{bmatrix}1&1\\1&-1\end{bmatrix}$, so the eigenvalues of $A^{13}$ are $\pm2^{6}\sqrt2$ and of $A^{19}$ are $\pm2^{9}\sqrt2$ (GATE 2025, 2012).
- Constant row sum $c$: then $c$ is an eigenvalue with eigenvector $(1,\dots,1)^T$ (GATE 2021: $J-I$ gives 3).
- Rank-1 $uv^T$: the eigenvalues are $v^Tu$ and $0$ (repeated).
- Complex eigenvalues of a real matrix come in conjugate pairs (GATE 2016: $\det=(2+i)(2-i)\cdot3=15$).
- A real symmetric matrix has real eigenvalues, and its eigenvectors for distinct eigenvalues are orthogonal (GATE 2014: dot product 0).
- Cayley-Hamilton: $A$ satisfies its own characteristic polynomial. Use it for $A^{-1}$ and for high powers.
- Diagonalization: $A=PDP^{-1}$ needs $n$ independent eigenvectors. Distinct eigenvalues are sufficient. Similar matrices $P^{-1}AP$ have the same eigenvalues, with eigenvectors $P^{-1}v$.
- Eigenvectors: solve $(A-\lambda I)v=0$. For 3x3, use the cross product of two rows of $(A-\lambda I)$; IOE B.E. teaches this as the "rule of cross multiplication" (sjmathtube).

**Linear programming**
- The optimum is at a corner of the feasible region: evaluate $Z$ at every vertex.
- Unbounded region: check the direction of improvement.
- Simplex basics: slack variables. Duality: the primal max equals the dual min.

**Vector algebra**
- $\vec a\cdot\vec b=|a||b|\cos\theta$ and $|\vec a\times\vec b|=|a||b|\sin\theta$ (the area of the parallelogram).
- Lagrange identity: $|\vec a\times\vec b|^2=a^2b^2-(\vec a\cdot\vec b)^2$.
- Box product $[\vec a\,\vec b\,\vec c]$ = volume of the parallelepiped. It is 0 iff the vectors are coplanar.
  - Tetrahedron volume: $\tfrac16[\ ]$.
  - $[\vec a\,\vec b\,\vec a\times\vec b]=|\vec a\times\vec b|^2$ (Q12).
  - $[\vec a\times\vec b,\ \vec b\times\vec c,\ \vec c\times\vec a]=[\vec a\vec b\vec c]^2$.
- Vector triple product: $\vec a\times(\vec b\times\vec c)=(\vec a\cdot\vec c)\vec b-(\vec a\cdot\vec b)\vec c$.
  - $\sum\hat i\times(\vec a\times\hat i)=2\vec a$ (Q13).
- Products of four vectors:
  - $(\vec a\times\vec b)\cdot(\vec c\times\vec d)=(\vec a\cdot\vec c)(\vec b\cdot\vec d)-(\vec a\cdot\vec d)(\vec b\cdot\vec c)$.
  - $(\vec a\times\vec b)\times(\vec c\times\vec d)=[\vec a\vec b\vec d]\vec c-[\vec a\vec b\vec c]\vec d$.
- Reciprocal system: $\vec a'=\frac{\vec b\times\vec c}{[\vec a\vec b\vec c]}$, and cyclically for $\vec b'$, $\vec c'$.
  - $\vec a\cdot\vec a'=1$ and $\vec a\cdot\vec b'=0$.
  - $[\vec a'\vec b'\vec c'][\vec a\vec b\vec c]=1$.
  - $\vec a\times\vec a'+\vec b\times\vec b'+\vec c\times\vec c'=0$.
  - $\hat i,\hat j,\hat k$ is self-reciprocal.
- Angle bisector of $\vec u,\vec v$: $\hat u+\hat v$. If $\|u\|=2\|v\|$ then $u+2v$ bisects (GATE 2017).

**Vector calculus**
- Directional derivative: $\nabla\phi\cdot\hat a$. Its maximum is $|\nabla\phi|$, in the direction $\nabla\phi$. The normal to the surface $\phi=c$ is $\nabla\phi$.
- Divergence of the position vector: $\nabla\cdot\vec r=3$ (Q15 and GATE 2013/2011). Also $\nabla\times\vec r=0$, $\nabla r^n=nr^{n-2}\vec r$, $\nabla\cdot(r^n\vec r)=(n+3)r^n$.
  - Hence a radial field with $|A|=Kr^n$ is solenoidal iff $n=-2$ (GATE 2012).
- Identities:
  - $\nabla\cdot(\nabla\times\vec F)=0$ (Q17) and $\nabla\times\nabla\phi=0$.
  - $\nabla\times(\nabla\times\vec F)=\nabla(\nabla\cdot\vec F)-\nabla^2\vec F$ (GATE 2005).
  - $\nabla\cdot(\phi\vec F)=\nabla\phi\cdot\vec F+\phi\nabla\cdot\vec F$.
- Solenoidal: $\nabla\cdot\vec F=0$ (Q14). Irrotational or conservative: $\nabla\times\vec F=0$. Then $\vec F=\nabla\phi$ and the line integral is path-independent (GATE 2017).
- Gauss: $\oiint\vec F\cdot\hat n\,dS=\iiint\nabla\cdot\vec F\,dV$.
  - $\oiint\vec r\cdot\hat n\,dS=3V$. For the sphere of radius $a$, $\vec F=\vec r$ gives $4\pi a^3$ (Q15: $a=3$ gives $108\pi$).
- Stokes: $\oint\vec F\cdot d\vec r=\iint(\nabla\times\vec F)\cdot\hat n\,dS$.
- Green: $\oint(M\,dx+N\,dy)=\iint(N_x-M_y)\,dA$. Area $=\tfrac12\oint(x\,dy-y\,dx)$. Astroid area: $\tfrac38\pi a^2$, a repeated IOE B.E. item.
- Work $=\int_C\vec F\cdot d\vec r$. Parametrise; for a closed curve, use Stokes or Green.
- Angular velocity $\vec\omega=\tfrac12\nabla\times\vec v$ (GATE 1993).
- In 2-hour CBT conditions, most items reduce to 1-3 lines. Use identities and theorems instead of brute-force integration.

## Patterns & frequency

**Evidence quality.** Real IOE M.Sc. frequency data does not exist publicly. The patterns below are inferred from:
- (a) the official marks split (Basic 3, Algebra 8, Vector 6);
- (b) the single coaching mock (BEA 2074 BS, Q1-Q17);
- (c) recent IOE B.E. Engineering Mathematics II board questions (sjmathtube index: 2081 Ashwin, 2082 Bhadra, 2083 Baisakh);
- (d) GATE topic counts.

1. **Coaching mock (BEA 2074), in-scope items.**
   - 17 of its 40 math questions are in scope, which matches the official 3+8+6 = 17 split.
   - Spread: 1 sets, 2 coordinate geometry (cube diagonals, hyperbola eccentricity), 2 equations (modulus inequality, root condition), 1 complex ($\omega$), 1 series (telescoping), 2 P&C (arrangement with restriction, circular), 1 matrix type (skew-Hermitian), 1 eigenvalue (2x2), 4 vector algebra (box product, $\sum\hat i\times(\vec a\times\hat i)$, reciprocal system), 3 vector calculus (solenoidal constant, Gauss on a sphere, div curl = 0).
   - LP, polynomials-proper and diagonalization are absent from this one mock.
2. **IOE B.E. EM-II board pattern, 2081-2083.** These subjective questions show what IOE teachers set.
   - Vector calculus appears every sitting: directional derivative at $(1,2,1)$ (twice); prove solenoidal; $\operatorname{div}\operatorname{grad}(x^3+y^3+z^3-3xyz)$; $\nabla\times\nabla\phi$; work done around $x^2+y^2=1$; $\vec a\cdot\dot{\vec a}=0$ and $\vec a\times\dot{\vec a}=0$ conditions; Green's theorem area of an astroid or hypocycloid (all three years); Gauss on a tetrahedron, parallelepiped or cylinder (all three years); Stokes on a square or triangle.
   - Matrices: rank of a 3x3 / 3x4 / 3x5 matrix (all three years); linear independence; eigenvalues of a 3x3 matrix; eigenvectors; consistency of a system; Cayley-Hamilton for $A^{-1}$; diagonalising a 2x2; quadratic form to canonical form (all three years).
   - EM-I (2082 Chaitra paper, OCR'd): rotation of axes by 30°; line-plane intersection; sphere through a circle; right circular cone with given axis and semi-vertical angle 30°.
3. **GATE (EC and CS), as comparable MCQ evidence.**
   - Linear algebra: about 2.9 marks per GATE CS paper on average (gateoverflow mark table, 2021-2026). pyqbox counts 103 linear-algebra questions in GATE CS from 1994-2026, about 49% of CS engineering-math questions.
   - Recurring GATE motifs: product of eigenvalues = det; eigenvalues of $A^k$; triangular matrix; eigenvalues from trace and det with unknown entries; rank-1 matrices; determinant scaling and row swaps; non-trivial solution conditions; divergence and curl of simple fields; Gauss and Stokes recognition; irrotational and solenoidal constants.
4. **Expected IOE weighting**, my inference for prioritising.
   - Highest yield per study hour: eigenvalue shortcuts, determinant properties, vector identities and triple products, the div/curl/solenoidal/irrotational family, and Gauss's theorem with $\vec r$.
   - Next: P&C counting, the $\omega$ and modulus tricks, telescoping series, conic eccentricity, 3D direction cosines.
   - LP probably appears as at most one corner-point question. No public evidence was found.

## Sources consulted (including dead ends)

**Used (yielded content)**
- TU IOE Entrance Examination Board, *Information Brochure 2081 B.S.*, <https://portal.tu.edu.np/downloads/2025_08_18_12_19_55.pdf>. Official syllabus and format; NO sample questions.
- ioe.promod.com.np, "IOE M.Sc Entrance Model Questions" (2018-11-22), <https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html>. Four JPG scans of the BEA Thapathali Entrance Model Examination-1 (2074/11/05). Source of Q-set A.
- GATE CS Mastery PYQ pages (official GATE CS questions with the official key), <https://static.gatecsmastery.com/pyq/subject/engineering-mathematics/linear-algebra/> and the individual question pages cited above.
- ExamSIDE GATE ECE vector calculus PYQs, <https://questions.examside.com/past-years/gate/gate-ece/engineering-mathematics/vector-calculus>. 27 questions listed, 6 transcribed. There are 57 GATE ECE linear-algebra questions at /linear-algebra; the math is SVG-only, so I did not transcribe them.
- Scribd, "SECTION A MSc Entrance MCQs" (156 pp.), <https://www.scribd.com/document/992722960/SECTION-A-MSc-Entrance-MCQs>. Read via its public page JSONP. Chatbot-style compilation; answer keys contain errors (flagged above).
- sjmathtube, "Engineering Mathematics II Past Questions | IOE", <https://sjmathtubeofficial.com/engineering-mathematics-ii-past-questions-ioe/>. Index of 67 questions from 2081-2083.
- subeshyadav.com.np pages for IOE Engineering Mathematics I, II and III (syllabus units and PDF mirrors).
- res.cloudinary IOE EM-I 2082 Chaitra paper (OCR quality poor), <https://res.cloudinary.com/dbfo8ibyu/raw/upload/ioe-papers/1st-sem/1st-sem_Engineering%20Mathematics%20I.pdf>.
- gateoverflow linear algebra tag page (mark distribution table only).
- pyqbox GATE CS linear algebra statistics page.
- edusanjal MSc entrance exam page and ioenotes MSc entrance page (format only).

**Dead ends**
- Scribd "IOE Memory Based Sets" (887177854): these are B.E. entrance sets (physics/mechanics), not M.Sc.; preview only.
- Scribd "IOE Model Questions" 2077 (749552169/749552176), "IOE-SET-1/6 Questions 2023", "IOE Full Mock Test New Format", "IOE Entrance Past Question 2080 Bibek Subedi": all B.E. (undergraduate) entrance, not M.Sc. Not used.
- Scribd "Sample Questions MSC" (533402570): IGIDR (India) economics MSc, irrelevant.
- pcampus MSc brochure 2074 (2018) and 2075: format and syllabus only, no questions.
- collegenp, edusanjal and ioeagrineer.blogspot: notices and syllabus only, no math questions. cavestudy (search results only) covers B.E. entrance.
- NEC licence exam:
  - Pana Academy Civil NEC past set 1 (2080-08-24) has no pure-math questions.
  - Yashi Academy "NEC Electronics, Communication and Information Engg Past Questions" (Scribd 974432355, 4 pp.) has only one math-adjacent item (a Fourier series of an odd function, out of scope).
  - NEC Model Set 1 (Scribd 698172811) is civil.
  - Conclusion: the NEC licence syllabus is discipline-specific, and I found **no NEC MCQs on algebra or vectors**.
- Nepal PSC / Lok Sewa: the promod "Loksewa objective questions for BEX" page appeared in search but is EC-subject content; not opened.
- ec.gateoverflow.in: 403 on direct fetch, 404 via extractor.
- ExamSIDE pages: math is server-rendered MathJax SVG with no TeX source. I transcribed items from browser screenshots, and took answers from the embedded explanations.
- Facebook posts ("Memory based IOE Entrance Questions 2082", PI Academy): these are B.E. entrance and need login; not used.
- studocu EM-III 2078 solutions: preview only, not used.
