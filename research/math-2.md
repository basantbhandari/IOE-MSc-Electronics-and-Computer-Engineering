# Research notes: Mathematics B, part 2 (Calculus, Statistics & Probability, Trigonometry & Logarithm, Transforms)

These are research notes, not book text. Every question below was copied from the cited source. Where the source gave no answer, the answer is marked **[researcher-computed]**. Treat those as unverified keys.

## Syllabus

Official source: IOE Entrance Examination Board, *Information Brochure 2081 B.S. (2025 A.D.)*, §3.1.2 "Mathematics [40x1]", Mathematics – B (for all streams except B.Arch). The 2078 curriculum, mirrored on ioeagrineer.blogspot.com, has the same wording and the same marks.

| Unit | Weight (Qs × 1 mark) | Official topic list |
|---|---|---|
| 4. Calculus | 12 | Limits and Continuity, Ordinary and Partial Differentiation; Indefinite and definite Integration; Application of Derivatives and Anti-derivatives; Ordinary Differential Equations |
| 5. Elementary Statistics and Probability | 3 | (no sub-list given) |
| 6. Elementary Trigonometry, Logarithm | 4 | (no sub-list given) |
| 7. Transforms: Laplace transform, Fourier series | 4 | (no sub-list given) |

These units total **23 of the 40 math questions**. The brochure says the Section-A depth is "similar to Bachelor Level", which means IOE Engineering Mathematics I–III:
- **EM-I** (ENSH 101): derivatives, L'Hôpital, Taylor/Maclaurin, asymptotes, curvature, improper integrals, beta/gamma, area/volume/arc length, and first-order ODEs (variable separable, homogeneous, linear, Bernoulli, Clairaut). It also covers second-order constant-coefficient ODEs and Cauchy–Euler equations.
- **EM-II** (ENSH 151): partial derivatives, Euler's theorem, Jacobians, Lagrange multipliers, multiple integrals, and Laplace transform (direct, inverse, ODE solution).
- **EM-III** (ENSH 201): Fourier series (full range and half range), Fourier integral/transform, and Z-transform.

Source for these topic lists: the TU syllabus as reproduced on subeshyadav.com.np, and the sjmathtube EM-II index. The exam also allows non-programmable calculators and has 10% negative marking (brochure §2.2).

## Found questions

Types used: **IOE-MSc-past-memory** (none found), **IOE-official-model** (none found), **coaching-model**, **GATE**, **NEC-licence** (none found), **other** (IOE B.E. semester-exam questions).

### A. Coaching model: BEA Thapathali "M.Sc in Engineering Entrance Model Examination-1" (Q18–Q40, the in-scope items)

- **Source:** https://ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html. The paper is scanned as image pages "Model 1.jpg" (Q15–30) and "Model 3.jpg" (Q31–40). Page "Model 2.jpg" (Q1–14) covers sets, geometry, algebra and vectors, which belong to part 1.
- **Year:** 2074/11/05 B.S. (≈ Feb 2018).
- **Type:** coaching-model. The header reads "Tribhuvan University, Institute of Engineering", but the watermark and footer say "Lok Sewa Preparation Classes via BEA Thapathali". It is not an official IOE paper.
- **Answers:** the options highlighted in yellow on the scan.
- The paper has 40 math questions plus English, F.M. 50, 1 hour.
- Q18–Q40 are exactly 23 items, which matches the 12 + 3 + 4 + 4 syllabus weights: Q18–21 trig/log, Q22–25 transforms, Q26–37 calculus, Q38–40 probability/statistics, plus one more Laplace item.

#### Trigonometry & logarithm
1. **Q18.** The value of $\frac{\tan^2\theta}{1+\tan^2\theta}+\frac{\cot^2\theta}{1+\cot^2\theta}=$ ……  
   a) $1$  b) $-1$  c) $2\tan\theta$  d) $-2\cot\theta$. **Answer (highlighted): a) 1**
2. **Q19.** If $\sin^2\theta=\frac14$ then general value of $\theta$ is  
   a) $2n\pi\pm\frac{\pi}{3}$  b) $n\pi\pm\frac{\pi}{3}$  c) $n\pi\pm\frac{\pi}{6}$  d) $n\pi+(-1)^n\frac{\pi}{3}$. **Answer: c)**
3. **Q20.** If $x=\log_b a,\ y=\log_c b,\ z=\log_a c$ then $xyz$ is  
   a) 0  b) 1  c) 2  d) 3. **Answer: b) 1**
4. **Q21.** $\sin\left[\tan^{-1}\frac{1-x^2}{2x}+\cos^{-1}\frac{1-x^2}{1+x^2}\right]$ is equal  
   a) 0  b) 1  c) $\frac{1}{\sqrt2}$  d) $\sqrt2$. **Answer: b) 1**

#### Transforms (Laplace, Fourier)
5. **Q22.** Laplace transform of $f(t)=\begin{cases}k, & 0<t<c\\ 0, & t\ge c\end{cases}$ is  
   a) $-\frac{k}{s}e^{-cs}$  b) $\frac{k}{s}(1+e^{-cs})$  c) $\frac{k}{s}(1-e^{-cs})$  d) $\frac{k}{s}(1+e^{cs})$. **Answer: c)**
6. **Q23.** Inverse Laplace Transform of $\frac{s}{(s+3)^2+1}$ is  
   a) $e^{-3t}(\cos t-3\sin t)$  b) $e^{-3t}(\cos t+3\sin t)$  c) $e^{-3t}(3\sin t-\cos t)$  d) $e^{-3t}(3\sin t+\cos t)$. **Answer: a)**
7. **Q24.** Fourier series of the function $f(x)=$ [the scan shows "$f(x)=-\pi\le x\le\pi$"; the "$x,$" after "=" is illegible, and the key implies $f(x)=x$] is  
   a) $2\sum_{n=1}^{\infty}(-1)^{n+1}\frac{\sin nx}{n}$  b) $2\sum_{n=1}^{\infty}(-1)^{n}\frac{\sin nx}{n}$  c) $\sum_{n=1}^{\infty}\frac{\sin nx}{n}$  d) $\sum_{n=1}^{\infty}(-1)^n\frac{\sin nx}{n^2}$. **Answer: a)**
8. **Q25.** If $f(x)=x^2\ (0\le x\le1)$ then in half range cosine series Fourier coefficient $a_n=$  
   a) $\frac{4}{n^2\pi^2}$  b) $\frac{2}{n^2\pi^2}$  c) $\frac{4(-1)^n}{n^2\pi^2}$  d) $\frac{2(-1)^n}{n^2\pi^2}$. **Answer: c)**
9. **Q39.** Laplace transform $t^n e^{at}$ is  
   a) $\frac{n!}{(s-a)^{n+1}}$  b) $\frac{n!}{(s+a)^{n+1}}$  c) $\frac{n!}{(s-a)^n}$  d) none of the above. **Answer: a)**

#### Calculus: limits, continuity, differentiation
10. **Q26.** $\lim_{x\to1}(1-x)\tan\left(\frac{\pi x}{2}\right)=$ ……  
    a) $\frac{\pi}{2}$  b) $\pi$  c) $\frac{2}{\pi}$  d) 0. **Answer: c)**
11. **Q27.** If the function $f(x)=\begin{cases}5x-4 & \text{if } 0<x\le1\\ 4x^2+3bx & \text{if } 1<x<2\end{cases}$ is continuous at every point of its domain, then the value of $b$ is  
    a) $-1$  b) 0  c) 1  d) 2. **Answer: a) −1**
12. **Q28.** If $y=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots\infty$ then $\frac{dy}{dx}$  
    a) $y$  b) $y-1$  c) $y+1$  d) 1. **Answer: a) y**
13. **Q29.** If $f(x)=\log_e(\log_e x)$, then $f'(x)$ at $x=e$ is  
    a) $e$  b) $e^{-1}$  c) 1  d) 0. **Answer: b)**
14. **Q30.** The point at which the tangent to the curve $y=2x^2-x+1$ is parallel $y=3x+9$  
    a) (2,1)  b) (1,2)  c) (3,9)  d) (−2,1). **Answer: b)**
15. **Q33.** If $U=f(x,y)=\frac{x^2+y^2}{x+y}\ (x\ne -y)$ then $\frac{\partial u}{\partial x}+\frac{\partial u}{\partial y}=$  
    a) 1  b) 0  c) $u$  d) $2u$. **Answer (highlighted): c) u.** *Note:* as printed, the stem lacks the $x$, $y$ multipliers. The keyed answer only holds for Euler's form $x u_x + y u_y = 1\cdot u$, since $u$ is homogeneous of degree 1.

#### Calculus: integration and applications
16. **Q31.** $\int\frac{a^{\sqrt x}}{\sqrt x}dx=$  
    a) $2a^{\sqrt x}\log_e a+c$  b) $2a^{\sqrt x}\log_a e+c$  c) $2a^{\sqrt x}\log_{10}a+c$  d) $2a^{\sqrt x}\log_a 10+c$. **Answer: b)**
17. **Q32.** The value of $\int_{-a}^{a}\frac{dx}{x+x^3}$ is  
    a) 0  b) $2\int_0^a\frac{dx}{x+x^3}$  c) $\int_0^a\frac{1}{1+x^6}dx$  d) $\int_0^a\frac{dx}{1+(a-x)^3}$. **Answer: a) 0.** The integrand is odd. Strictly it is an improper integral at 0; the key uses the principal-value/odd-function idea.
18. **Q36.** $\int_0^{\pi/2}\sin^4\theta\cos^4\theta\,d\theta=$  
    a) $\frac{4}{35}$  b) $\frac{2}{35}$  c) $\frac{35}{4}$  d) $\frac{35}{2}$. **Answer (highlighted): b) 2/35.** *Key looks wrong.* By Wallis, $\int_0^{\pi/2}\sin^4\cos^4=\frac{3\cdot1\cdot3\cdot1}{8\cdot6\cdot4\cdot2}\cdot\frac{\pi}{2}=\frac{3\pi}{256}$. The value $2/35$ is $\int_0^{\pi/2}\sin^4\theta\cos^3\theta\,d\theta$, so the stem was probably meant to read $\cos^3$ [researcher check].
19. **Q37.** The line joining the points (0,0) and (b,a) revolved about the axis of x. Volume of the solid to so generated is  
    a) $\frac13\pi ab^2$  b) $\frac13\pi a^2b$  c) $\frac43\pi ab^2$  d) $\frac13\pi a^2 b$. **Answer: b).** Options b and d are printed identically on the scan.

#### Calculus: ODE
20. **Q34.** Integrating factor the differential equation $\tan x\frac{dy}{dx}+y=\sin x$ is  
    a) $\log\sec x$  b) $\log\sin x$  c) $\sec x$  d) $\sin x$. **Answer: d)**
21. **Q35.** Differential equation $x\,dx-y\,dy=0$ represents a  
    a) circle  b) ellipse  c) parabola  d) hyperbola. **Answer: d)**

#### Probability & statistics
22. **Q38.** The probability of solving a question paper by three students are $\frac12,\frac14,\frac16$ respectively probability of question being solved will be  
    a) $\frac{33}{48}$  b) $\frac{35}{48}$  c) $\frac{31}{48}$  d) $\frac{37}{48}$. **Answer: a)**
23. **Q40.** Which of the following statement is NOT true?  
    a) In a negative skewed distribution, mode>mean>media  b) In a positively skewed distribution, mean>median>mode  c) In symmetric distribution, the value of mean, mode and median are the same  d) The measure of skewness is dependent upon the amount the dispersion. **Answer: a).** *Note:* d) is also arguably false, because relative skewness coefficients do not depend on dispersion.

### B. GATE previous-year questions (official papers, transcribed on GATE Overflow)

Key to answer labels: "source" means the answer was stated on the cited page. "[researcher-computed]" means I worked it out. GO-EC tag-page snippets cut long option lists, so truncated options are marked "…(truncated in source snippet)".

#### Limits & continuity
24. **GATE ECE 2014 Set 2 Q4** (1 mark). Source: https://ec.gateoverflow.in/470/gate-ece-2014-set-2-question-4. Type: GATE.  
    The value of $$\lim_{x\rightarrow\infty}\left(1+\tfrac{1}{x}\right)^{x}$$ is  
    (A) $\ln 2$ (B) $1.0$ (C) $e$ (D) $\infty$. **Answer: (C)** [researcher-computed]
25. **GATE CSE 2022 Q24** (1 mark, NAT). Source: https://gateoverflow.in/371912/gate-cse-2022-question-24. Type: GATE.  
    The value of the following limit is ________. $$\lim_{x\to0^{+}}\frac{\sqrt{x}}{1-e^{2\sqrt{x}}}$$ **Answer: −0.5** [researcher-computed]
26. **GATE ECE 1993 Q2.1**. Source: https://ec.gateoverflow.in/engineering-mathematics/calculus (tag listing). Type: GATE.  
    $\lim_{x\rightarrow0}\frac{x\left(e^{x}-1\right)+2(\cos x-1)}{x(1-\cos x)}$ is. Options were not shown in the source snippet. **Answer: 1** [researcher-computed by series expansion]
27. **GATE CSE 2025 Set 1 Q21** (NAT). Source: https://gateoverflow.in/460059/gate-cse-2025-set-1-question-21. Type: GATE.  
    Consider the given function $f(x)$. $$f(x)=\begin{cases}ax+b & \text{for } x<1\\ x^{3}+x^{2}+1 & \text{for } x\ge1\end{cases}$$ If the function is differentiable everywhere, the value of $b$ must be ________. (rounded off to one decimal place). **Answer: −2.0** [researcher-computed: $a=5$, $a+b=3$]
28. **GATE CSE 2021 Set 2 Q25** (NAT). Source: https://gateoverflow.in/357515/gate-cse-2021-set-2-question-25. Type: GATE.  
    Suppose that $f:\mathbb{R}\rightarrow\mathbb{R}$ is a continuous function on the interval $[-3,3]$ and a differentiable function in the interval $(-3,3)$ such that for every $x$ in the interval, $f'(x)\le2$. If $f(-3)=7$, then $f(3)$ is at most __________. **Answer: 19** [researcher-computed, MVT]

#### Applications of derivatives (maxima/minima, monotonicity, Taylor)
29. **GATE CSE 1997 Q4.1**. Source: https://gateoverflow.in/2242/gate-cse-1997-question-4-1. Type: GATE.  
    What is the maximum value of the function $f(x)=2x^{2}-2x+6$ in the interval $[0,2]$?  
    (1) 6 (2) 10 (3) 12 (4) 5.5. **Answer: (2) 10** [researcher-computed]
30. **GATE CSE 2023 Q18** (MSQ). Source: https://gateoverflow.in/399293/gate-cse-2023-question-18. Type: GATE.  
    Let $$f(x)=x^{3}+15x^{2}-33x-36$$ be a real-valued function. Which of the following statements is/are TRUE?  
    (1) $f(x)$ does not have a local maximum. (2) $f(x)$ has a local maximum. (3) $f(x)$ does not have a local minimum. (4) $f(x)$ has a local minimum. **Answer: (2) and (4)** (source answer post)
31. **GATE ECE 2017 Set 2 Q30** (NAT). Source: https://ec.gateoverflow.in/engineering-mathematics/calculus. Type: GATE.  
    The minimum value of the function $f(x)=\frac{1}{3}x(x^2-3)$ in the interval $-100\le x\le100$ occurs at $x=$ ________. **Answer: −100** [researcher-computed: the endpoint beats the local minimum at $x=1$]
32. **GATE DA 2025 Q41** (MSQ). Source: https://gateoverflow.in/460981/gate-da-2025-question-41. Type: GATE.  
    Let $f:\mathbb{R}\rightarrow\mathbb{R}$ be a twice-differentiable function and suppose its second derivative satisfies $f''(x)>0$ for all $x\in\mathbb{R}$. Which of the following statements is/are ALWAYS correct?  
    (1) $f$ has a local minima (2) There does not exist $x$ and $y$, $x\ne y$, such that $f'(x)=f'(y)=0$ (3) $f$ has at most one global minimum (4) $f$ has at most one local minimum. **Answer: (2), (3), (4)** [researcher-computed; a GO comment says (3), (4). Verify against the official key.]
33. **GATE ECE 2016 Set 2 Q3**. Source: https://ec.gateoverflow.in/engineering-mathematics/calculus. Type: GATE.  
    As $x$ varies from $-1$ to $+3$, which one of the following describes the behaviour of the function $f(x)=x^{3}-3x^{2}+1$?  
    (A) $f(x)$ increases monotonically. …(B)–(D) truncated in source snippet. **Answer:** $f$ increases on $(-1,0)$, decreases on $(0,2)$, then increases on $(2,3)$ [researcher-computed]
34. **GATE ECE 2008 Q28**. Source: https://ec.gateoverflow.in/engineering-mathematics/calculus. Type: GATE.  
    In the Taylor series expansion of $\exp(x)+\sin(x)$ about the point $x=\pi$, the coefficient of $(x-\pi)^{2}$ is …(options truncated in source snippet). **Answer: $\frac{e^{\pi}}{2}$** [researcher-computed]

#### Integration
35. **GATE CSE 2025 Set 2 Q2**. Source: https://gateoverflow.in/460833/gate-cse-2025-set-2-question-2. Type: GATE.  
    The value of $x$ such that $x>1$, satisfying the equation $\int_1^x t\ln t\,dt=\frac{1}{4}$ is  
    (1) $\sqrt{e}$ (2) $e$ (3) $e^2$ (4) $e-1$. **Answer: (1) $\sqrt e$** (source: "Answer: A")
36. **GATE CSE 2014 Set 3 Q6** (NAT). Source: https://gateoverflow.in/2040/gate-cse-2014-set-3-question-6. Type: GATE.  
    If $\int\limits_0^{2\pi}|x\sin x|\,dx=k\pi$, then the value of $k$ is equal to ______. **Answer: 4** (source best answer)
37. **GATE CSE 2023 Q21** (NAT). Source: https://gateoverflow.in/399290/gate-cse-2023-question-21. Type: GATE.  
    The value of the definite integral $$\int_{-3}^{3}\int_{-2}^{2}\int_{-1}^{1}\left(4x^{2}y-z^{3}\right)dz\,dy\,dx$$ is _________. (Rounded off to the nearest integer). **Answer: 0** (source)
38. **GATE ECE 2016 Set 3 Q4** (NAT). Source: https://ec.gateoverflow.in/990/gate-ece-2016-set-3-question-4. Type: GATE.  
    The integral $\int\limits_{0}^{1}\frac{dx}{\sqrt{(1-x)}}$ is equal to _______. **Answer: 2** [researcher-computed]

#### Ordinary differential equations
39. **GATE ECE 2020 Q4**. Source: https://ec.gateoverflow.in/engineering-mathematics/differential-equations. Type: GATE.  
    The general solution of $\dfrac{d^{2}y}{dx^{2}}-6\dfrac{dy}{dx}+9y=0$ is  
    (A) $y=C_{1}e^{3x}+C_{2}e^{-3x}$ (B) $y=(C_{1}+C_{2}x)e^{-3x}$ (C) $y=(C$…(truncated in source snippet). **Answer: $y=(C_1+C_2x)e^{3x}$** [researcher-computed]
40. **GATE ECE 2024 Q1**. Source: https://ec.gateoverflow.in/3702/gate-ece-2024-question-1. Type: GATE.  
    The general form of the complementary function of a differential equation is given by $y(t)=(At+B)e^{-2t}$, where $A$ and $B$ are real constants determined by the initial condition. The corresponding differential equation is  
    (1) $\frac{d^{2}y}{dt^{2}}+4\frac{dy}{dt}+4y=f(t)$ (2) $\frac{d^{2}y}{dt^{2}}+4y=f(t)$ (3) $\frac{d^2y}{dt^2}+3\frac{dy}{dt}+2y=f(t)$ (4) $\frac{d^2y}{dt^2}+5\frac{dy}{dt}+6y=f(t)$. **Answer: (1)** [researcher-computed]
41. **GATE ECE 2005 Q1**. Source: https://ec.gateoverflow.in/tag/differential-equations. Type: GATE.  
    The following differential equation has $$3\frac{d^{2}y}{dt^{2}}+4\left(\frac{dy}{dt}\right)^{3}+y^{2}+2=x$$  
    degree $=2$, order $=1$ / degree $=3$, order $=2$ / degree $=4$, …(truncated in source snippet). **Answer: order 2, degree 1** [researcher-computed]
42. **GATE ECE 2005 Q4**. Source: https://ec.gateoverflow.in/engineering-mathematics/differential-equations. Type: GATE.  
    A solution of the following differential equation is given by $$\frac{d^{2}y}{dx^{2}}-5\frac{dy}{dx}+6y=0$$  
    (A) $y=e^{2x}+e^{-3x}$ (B) $y=e^{2x}+e^{3x}$ (C) $y=e^{-2x}+e^{3x}$ (D) …(truncated). **Answer: (B)** [researcher-computed]
43. **GATE ECE 2008 Q6**. Source: https://ec.gateoverflow.in/engineering-mathematics/differential-equations. Type: GATE.  
    Which of the following is a solution to the differential equation $\dfrac{dx(t)}{dt}+3x(t)=0$?  
    (A) $x(t)=3e^{-t}$ (B) $x(t)=2e^{-3t}$ (C) $x(t)=-\frac{3}{2}t^{2}$ (D) $x(t)=3t^{2}$. **Answer: (B)** [researcher-computed]
44. **GATE ECE 2006 Q5**. Source: https://ec.gateoverflow.in/engineering-mathematics/differential-equations. Type: GATE.  
    A solution for the differential equation $\dot{x}(t)+2x(t)=\delta(t)$ with initial condition $x(0-)=0$ is  
    (A) $e^{-2t}u(t)$ (B) $e^{2t}u(t)$ (C) $e^{-t}u(t)$ (D) $e^{t}$…(truncated). **Answer: (A)** [researcher-computed]

#### Laplace transform
45. **GATE ECE 1997 Q1.5**. Source: https://ec.gateoverflow.in/tag/laplace-transform. Type: GATE.  
    The Laplace Transform of $e^{\alpha t}\cos(\alpha t)$ is equal to [the source prints "$e\alpha t$"]  
    (A) $\frac{(s-\alpha)}{(s-\alpha)^2+\alpha^2}$ (B) $\frac{(s+\alpha)}{(s-\alpha)^2+\alpha^2}$ (C) $\frac{1}{(s-\alpha)^2}$… (D) truncated. **Answer: (A)** [researcher-computed, first shifting theorem]
46. **GATE ECE 1999 Q1.3**. Source: https://ec.gateoverflow.in/tag/laplace-transform. Type: GATE.  
    If $\mathcal L[f(t)]=F(s)$, then $\mathcal L[f(t-T)]$ is equal to  
    (A) $e^{sT}F(s)$ (B) $e^{-sT}F(s)$ (C) $\frac{F(s)}{1-e^{sT}}$ (D) …(truncated). **Answer: (B)** (ExamSIDE explanation: "the correct option is (B)")
47. **GATE ECE 2003 Q4**. Source: https://ec.gateoverflow.in/tag/laplace-transform. Type: GATE.  
    The Laplace transform of $i(t)$ is given by $$I(s)=\frac{2}{s(1+s)}$$ As $t\rightarrow\infty$, the value of $i(t)$ tends to  
    (A) 0 (B) 1 (C) 2 (D) $\infty$. **Answer: (C) 2** (ExamSIDE: "the correct option is (C)", final value theorem)
48. **GATE ECE 2005 Q31**. Source: https://ec.gateoverflow.in/tag/laplace-transform. Type: GATE.  
    In what range should $\operatorname{Re}(s)$ remain so that the Laplace transform of the function $e^{(n+2)t+5}$ exits? [sic; the original has $e^{(a+2)t+5}$, "exists"]  
    (A) $\operatorname{Re}(s)>a+2$ … (B)–(D) truncated. **Answer: (A)** (ExamSIDE: "the correct option is (A)")
49. **GATE ECE 1995 Q1.5**. Source: https://ec.gateoverflow.in/tag/laplace-transform. Type: GATE.  
    If $L[f(t)]=\frac{2(s+1)}{s^{2}+2s+5}$ then $f(0+)$ and $f(\infty)$ are given by  
    (A) 0, 2 respectively (B) 2, 0 respectively (C) 0, … (truncated). **Answer: (B) 2, 0** [researcher-computed: IVT/FVT]
50. **GATE ECE 2026 Q3**. Source: https://ec.gateoverflow.in/tag/laplace-transform. Type: GATE.  
    The Laplace Transform of the signal $x(t)=u(t-2)*(t\,u(t))$ is given by which of the following expressions? ["*" represents convolution operator]  
    (A) $\dfrac{e^{-2s}}{s^{2}(s-$…(truncated). **Answer: $\dfrac{e^{-2s}}{s^{3}}$** [researcher-computed, convolution and shifting]

#### Probability & statistics
51. **GATE CSE 2017 Set 2 Q48** (NAT). Source: https://gateoverflow.in/118513/gate-cse-2017-set-2-question-48. Type: GATE.  
    If a random variable $X$ has a Poisson distribution with mean 5, then the expectation $E\left[(x+2)^{2}\right]$ equals ___. **Answer: 54** ($=\operatorname{Var}+(\mu+2)^2=5+49$; also on source page)
52. **GATE IT 2007 Q57**. Source: https://gateoverflow.in/3499/gate-it-2007-question-57. Type: GATE.  
    In a multi-user operating system on an average, 20 requests are made to use a particular resource per hour. The arrival of requests follows a Poisson distribution. The probability that either one, three or five requests are made in 45 minutes is given by:  
    (1) $6.9\times10^6\times e^{-20}$ (2) $1.02\times10^6\times e^{-20}$ (3) $6.9\times10^3\times e^{-20}$ (4) $1.02\times10^3\times e^{-20}$. **Answer: (2)** [researcher-computed: $\lambda=15$, $6905.6\,e^{-15}=1.02\times10^6e^{-20}$]
53. **GATE CSE 2021 Set 2 Q22** (NAT). Source: https://gateoverflow.in/357518/gate-cse-2021-set-2-question-22. Type: GATE.  
    For a given biased coin, the probability that the outcome of a toss is a head is 0.4. This coin is tossed 1,000 times. Let X denote the random variable whose value is the number of times that head appeared in these 1,000 tosses. The standard deviation of X (rounded to 2 decimal place) is _________. **Answer: 15.49** [researcher-computed, $\sqrt{npq}=\sqrt{240}$]
54. **GATE CSE 2008 Q29**. Source: https://gateoverflow.in/427/gate-cse-2008-question-29. Type: GATE.  
    Let $X$ be a random variable following normal distribution with mean $+1$ and variance $4$. Let $Y$ be another normal variable with mean $-1$ and variance unknown. If $P(X\le-1)=P(Y\ge2)$, the standard deviation of $Y$ is  
    (1) 3 (2) 2 (3) $\sqrt2$ (4) 1. **Answer: (1) 3** [researcher-computed: $z=-1$ vs $z=3/\sigma$]
55. **GATE CSE 2008 Q27**. Source: https://gateoverflow.in/425/gate-cse-2008-question-27. Type: GATE.  
    Aishwarya studies either computer science or mathematics everyday. If she studies computer science on a day, then the probability that she studies mathematics the next day is 0.6. If she studies mathematics on a day, then the probability that she studies computer science the next day is 0.4. Given that Aishwarya studies computer science on Monday, what is the probability that she studies computer science on Wednesday?  
    (1) 0.24 (2) 0.36 (3) 0.4 (4) 0.6. **Answer: (3) 0.4** [researcher-computed]
56. **GATE CSE 1989 Q3-vii**. Source: https://gateoverflow.in/87141/gate-cse-1989-question-3-vii. Type: GATE.  
    Which of the following statements are FALSE?  
    (1) For poisson distribution, the mean is twice the variance. (2) In queuing theory, if arrivals occur according to poisson distribution, then the inter-arrival time is exponentially distributed. (3) The distribution of waiting time is independent of the service discipline used in selecting the waiting customers for service. (4) If the time between successive arrivals is exponential, then the time between the occurences of every third arrival is also exponential. **Answer: (1), (3), (4)** [researcher-computed; the item is tagged out-of-syllabus on GO]
57. **GATE CSE 2004 Q80**. Source: https://gateoverflow.in/1074/gate-cse-2004-question-80. Type: GATE.  
    A point is randomly selected with uniform probability in the $X-Y$ plane within the rectangle with corners at $(0,0),(1,0),(1,2)$ and $(0,2)$. If $p$ is the length of the position vector of the point, the expected value of $p^{2}$ is  
    (1) $\frac23$ (2) 1 (3) $\frac43$ (4) $\frac53$. **Answer: (4)** [researcher-computed: $E[x^2]+E[y^2]=\frac13+\frac43$]
58. **GATE CSE 2014 Set 1 Q2** (NAT). Source: https://gateoverflow.in/1717/gate-cse-2014-set-1-question-2. Type: GATE.  
    Suppose you break a stick of unit length at a point chosen uniformly at random. Then the expected length of the shorter stick is ________. **Answer: 0.25** [researcher-computed]
59. **GATE DS&AI 2024 Q26**. Source: https://gateoverflow.in/422936/gate-ds&ai-2024-question-26. Type: GATE.  
    A fair six-sided die (with faces numbered 1,2,3,4,5,6) is repeatedly thrown independently. What is the expected number of times the die is thrown until two consecutive throws of even numbers are seen?  
    (1) 2 (2) 4 (3) 6 (4) 8. **Answer: (3) 6** [researcher-computed: $1/p+1/p^2$, $p=\tfrac12$]

### C. Other: IOE B.E. Engineering Mathematics II (ENSH 151 / SH 151) semester-exam questions

- **Source:** the sjmathtube EM-II past-question index (https://sjmathtubeofficial.com/engineering-mathematics-ii-past-questions-ioe/) and its topic pages.
- **Type:** other (IOE-BE-past).
- **Wording:** the text below is **sjmathtube's condensed listing wording, not the exam's full wording**. The exam items are 2- or 4-mark written problems, not MCQs.
- **Answers:** quoted from sjmathtube's worked solutions where captured.
- **Why they matter:** they show which Laplace and Euler items IOE repeats every sitting.

60. **2083 Baisakh, Q1(a), 2 marks.** If $u=\sin^{-1}\!\left(\frac{x^2+y^2}{x+y}\right)$, show the required result. **Answer (source):** $x u_x+y u_y=\tan u$.
61. **2082 Bhadra, Q1(a).** Show $xu_x+yu_y=\sin 2u$ for the given inverse tangent.
62. **2081 Ashwin, Q1(a).** Use Euler's theorem for $u=\tan^{-1}(x^2+2y^2)$ [as listed].
63. **2083 Baisakh, Q4(a).** State existence criteria and find $\mathcal L\left\{\frac{1-e^t}{t}\right\}$. **Answer (source):** $\log\frac{s-1}{s},\ s>1$.
64. **2082 Bhadra, Q4(a).** State the condition and find $\mathcal L\{t\sin3t\}$. **Answer (source):** $\frac{6s}{(s^2+9)^2}$.
65. **2081 Ashwin, Q4(a).** Find $\mathcal L\left\{\frac{1-e^t}{t}\right\}$. This repeats Q63.
66. **2083 Baisakh, Q4(b).** Find $\mathcal L^{-1}\left\{\frac{1}{s^2-3s+2}\right\}$. **Answer (source):** $e^{2t}-e^{t}$.
67. **2082 Bhadra, Q4(b).** Find $\mathcal L^{-1}\{\cot^{-1}(s+1)\}$. **Answer (source):** $\frac{e^{-t}\sin t}{t}$.
68. **2081 Ashwin, Q4(b).** Find $\mathcal L^{-1}\left\{\frac{s}{(s+2)^3}\right\}$. **Answer:** $(t-t^2)e^{-2t}$ [researcher-computed]
69. **2083 Baisakh, Q12, 4 marks.** Solve $y''+4y'+4y=e^{-t}$ using Laplace transforms. **Answer (source):** $y=e^{-t}-(1+t)e^{-2t}$ (initial conditions not captured).
70. **2082 Bhadra, Q12.** Solve $x''-3x'+2x=e^{-t}$ using Laplace transforms. **Answer (source):** $x=\frac16e^{-t}-\frac32e^{t}+\frac43e^{2t}$.
71. **2081 Ashwin, Q12.** Solve $y''-y'+6y=e^{-t}$ using Laplace transforms. Answer not captured.

**Counts:**

| Type | Count |
|---|---|
| IOE-MSc-past-memory | 0 |
| IOE-official-model | 0 |
| coaching-model | 23 (BEA 2074) |
| GATE | 36 |
| NEC-licence | 0 |
| other (IOE-BE-past) | 12 |
| **Total** | **71** |

No trig/log GATE items were collected. GATE does not test elementary trigonometry or logarithms directly.

## High-yield formulas & tricks

### Limits & continuity
- Standard limits:
  - $\lim_{x\to0}\frac{\sin x}{x}=1$, $\lim_{x\to0}\frac{\tan x}{x}=1$, $\lim_{x\to0}\frac{1-\cos x}{x^2}=\frac12$
  - $\lim_{x\to0}\frac{e^x-1}{x}=1$, $\lim_{x\to0}\frac{a^x-1}{x}=\ln a$, $\lim_{x\to0}\frac{\ln(1+x)}{x}=1$
  - $\lim_{x\to a}\frac{x^n-a^n}{x-a}=na^{n-1}$
  - $\lim_{x\to\infty}(1+\frac{k}{x})^x=e^k$, $\lim_{x\to0}(1+kx)^{1/x}=e^k$
- **$1^\infty$ form:** $\lim f^g=e^{\lim g(f-1)}$.
- **L'Hôpital:** for $0/0$ or $\infty/\infty$, differentiate the numerator and the denominator separately. Convert $0\cdot\infty$ to a quotient first; BEA Q26 is $(1-x)\tan\frac{\pi x}{2}\to\frac{2}{\pi}$.
- **Series trick:** use $e^x=1+x+\frac{x^2}{2}+\dots$, $\sin x=x-\frac{x^3}{6}$, $\cos x=1-\frac{x^2}{2}+\frac{x^4}{24}$, $\ln(1+x)=x-\frac{x^2}{2}$ (GATE ECE 1993).
- **Continuity:** LHL = RHL = $f(a)$.
- **Differentiability:** LHD = RHD as well. A typical item has two unknowns $a,b$: use continuity plus matching derivatives (GATE CSE 2025).
- **MVT bound:** $f(b)\le f(a)+M(b-a)$ when $f'\le M$ (GATE CSE 2021).

### Differentiation
- $\frac{d}{dx}a^x=a^x\ln a$, $\frac{d}{dx}\log_a x=\frac{1}{x\ln a}$, $\frac{d}{dx}\tan^{-1}x=\frac{1}{1+x^2}$, $\frac{d}{dx}\sin^{-1}x=\frac{1}{\sqrt{1-x^2}}$.
- **Leibniz (n-th derivative of a product):** $(uv)_n=\sum_{r=0}^n\binom{n}{r}u_{n-r}v_r$.
- Standard n-th derivatives:
  - $D^n e^{ax}=a^ne^{ax}$
  - $D^n\sin(ax+b)=a^n\sin(ax+b+\frac{n\pi}{2})$
  - $D^n\frac{1}{ax+b}=\frac{(-1)^n n!\,a^n}{(ax+b)^{n+1}}$
- **Leibniz rule for integrals:** $\frac{d}{dx}\int_{a(x)}^{b(x)}f(t)\,dt=f(b)b'-f(a)a'$.
- **Euler's homogeneous theorem:** if $u$ is homogeneous of degree $n$, then $xu_x+yu_y=nu$ and $x^2u_{xx}+2xyu_{xy}+y^2u_{yy}=n(n-1)u$.
  - **Corollary** (IOE repeats this every paper): if $f(u)$ is homogeneous of degree $n$, then $xu_x+yu_y=n\frac{f(u)}{f'(u)}$.
  - Examples: $u=\sin^{-1}(\text{deg }1)$ gives $\tan u$; $u=\tan^{-1}(\text{deg }1)$ gives $\frac12\sin2u$; $u=\tan^{-1}(\text{deg }2)$ gives $\sin 2u$.
- **Total derivative:** $\frac{du}{dt}=u_x\frac{dx}{dt}+u_y\frac{dy}{dt}$.
- **Implicit derivative:** $\frac{dy}{dx}=-\frac{f_x}{f_y}$.
- **Jacobian:** $\frac{\partial(x,y)}{\partial(r,\theta)}=r$ for polar coordinates, and $J\cdot J'=1$.

### Applications of derivatives
- Tangent slope $=f'(x_0)$. "Tangent parallel to a line" means setting $f'(x)$ equal to that line's slope (BEA Q30). Normal slope $=-1/f'$.
- **Maxima/minima:** $f'=0$, then $f''<0$ gives a max and $f''>0$ gives a min. On a closed interval, **always compare the endpoints** (GATE CSE 1997, GATE ECE 2017).
- **Cubic shortcut:** $ax^3+bx^2+cx+d$ has a local max and a local min iff $b^2>3ac$.
- **Two variables:** with $rt-s^2>0$, $r<0$ gives a max and $r>0$ a min. $rt-s^2<0$ gives a saddle point.
- **Lagrange multipliers:** $\nabla f=\lambda\nabla g$.
- **Rolle/LMVT:** $f'(c)=\frac{f(b)-f(a)}{b-a}$.
- **Taylor:** $f(x)=\sum\frac{f^{(n)}(a)}{n!}(x-a)^n$, so the coefficient of $(x-a)^2$ is $f''(a)/2$.
- **Radius of curvature:** $\rho=\frac{(1+y'^2)^{3/2}}{|y''|}$.

### Integration
- **Standard integrals:**
  - $\int\frac{dx}{x^2+a^2}=\frac1a\tan^{-1}\frac xa$
  - $\int\frac{dx}{x^2-a^2}=\frac{1}{2a}\ln\left|\frac{x-a}{x+a}\right|$
  - $\int\frac{dx}{\sqrt{a^2-x^2}}=\sin^{-1}\frac xa$
  - $\int\frac{dx}{\sqrt{x^2\pm a^2}}=\ln|x+\sqrt{x^2\pm a^2}|$
  - $\int a^x dx=\frac{a^x}{\ln a}$
  - $\int e^{ax}\sin bx\,dx=\frac{e^{ax}}{a^2+b^2}(a\sin bx-b\cos bx)$
  - $\int e^x[f+f']dx=e^xf$
- **Substitution:** $\int\frac{a^{\sqrt x}}{\sqrt x}dx=\frac{2a^{\sqrt x}}{\ln a}=2a^{\sqrt x}\log_a e$ (BEA Q31). The trick is that $1/\ln a=\log_a e$.
- **Definite-integral properties:**
  - $\int_{-a}^{a}f=0$ for odd $f$ and $2\int_0^a f$ for even $f$ (BEA Q32, GATE CSE 2023 triple integral).
  - $\int_0^a f(x)dx=\int_0^a f(a-x)dx$
  - $\int_0^{2a}f=2\int_0^a f$ if $f(2a-x)=f(x)$
  - For $|x\sin x|$-type integrands, split at the zeros (GATE CSE 2014).
- **Wallis (Walli's) formula:**
  - $\int_0^{\pi/2}\sin^n x\,dx=\int_0^{\pi/2}\cos^n x\,dx=\frac{(n-1)(n-3)\cdots}{n(n-2)\cdots}\times\left(\frac{\pi}{2}\text{ if } n \text{ even}; 1\text{ if odd}\right)$
  - $\int_0^{\pi/2}\sin^m\cos^n=\frac{[(m-1)(m-3)\cdots][(n-1)(n-3)\cdots]}{(m+n)(m+n-2)\cdots}\times\left(\frac{\pi}{2}\text{ only if both } m,n \text{ even}\right)$
  - Check: $\sin^4\cos^4\to\frac{3\pi}{256}$ and $\sin^4\cos^3\to\frac{2}{35}$.
- **Beta/Gamma:**
  - $\Gamma(n+1)=n\Gamma(n)=n!$, $\Gamma(\frac12)=\sqrt\pi$
  - $B(m,n)=\int_0^1x^{m-1}(1-x)^{n-1}dx=\frac{\Gamma(m)\Gamma(n)}{\Gamma(m+n)}$
  - $\int_0^{\pi/2}\sin^{p}\theta\cos^{q}\theta\,d\theta=\frac12B\left(\frac{p+1}{2},\frac{q+1}{2}\right)$
  - $\int_0^\infty e^{-x^2}dx=\frac{\sqrt\pi}{2}$
- **Applications:**
  - Area $=\int|y_1-y_2|dx$
  - Volume about the x-axis $=\pi\int y^2dx$ (cone check: $\frac13\pi a^2 b$, BEA Q37)
  - Arc length $=\int\sqrt{1+y'^2}dx$
  - Surface of revolution $=2\pi\int y\,ds$
- **Improper integral:** $\int_0^1\frac{dx}{\sqrt{1-x}}=2$; $\int_0^1x^{-p}dx$ converges iff $p<1$.

### Ordinary differential equations
- **Order** is the highest derivative. **Degree** is the power of the highest derivative once the equation is polynomial in derivatives (GATE ECE 2005: order 2, degree 1).
- **Variable separable:** $x\,dx-y\,dy=0\Rightarrow x^2-y^2=c$, a hyperbola (BEA Q35). $x\,dx+y\,dy=0$ gives a circle.
- **Homogeneous:** put $y=vx$.
- **Linear first-order:** $y'+Py=Q$ has IF $=e^{\int P\,dx}$ and solution $y\cdot\text{IF}=\int Q\cdot\text{IF}\,dx$. Divide by the leading coefficient first; for BEA Q34, $P=\cot x$ gives IF $=\sin x$.
- **Bernoulli:** $y'+Py=Qy^n$; put $z=y^{1-n}$.
- **Exact:** $M\,dx+N\,dy=0$ is exact iff $M_y=N_x$. Solution: $\int M\,dx$ ($y$ const) $+\int(\text{terms of }N\text{ free of }x)dy=c$.
- **Integrating factors for non-exact equations:** $\frac{M_y-N_x}{N}=f(x)\Rightarrow e^{\int f dx}$; for a homogeneous equation, IF $=\frac{1}{Mx+Ny}$.
- **Clairaut:** $y=px+f(p)$ has general solution $y=cx+f(c)$.
- **Constant coefficients:** solve the auxiliary equation.
  - Real distinct roots: $c_1e^{m_1x}+c_2e^{m_2x}$
  - Repeated root: $(c_1+c_2x)e^{mx}$ (GATE ECE 2020, 2024)
  - Complex roots $\alpha\pm i\beta$: $e^{\alpha x}(c_1\cos\beta x+c_2\sin\beta x)$
- **Particular integrals:**
  - $\frac{1}{f(D)}e^{ax}=\frac{e^{ax}}{f(a)}$ when $f(a)\ne0$. If $f(a)=0$, multiply by $x$ and differentiate $f$.
  - $\frac{1}{f(D^2)}\sin ax=\frac{\sin ax}{f(-a^2)}$
  - $\frac{1}{f(D)}x^m$: expand $[f(D)]^{-1}$ as a series.
  - $\frac{1}{f(D)}e^{ax}V=e^{ax}\frac{1}{f(D+a)}V$
- **Cauchy–Euler:** $x^2y''+\dots$; put $x=e^z$, so $xD=\theta$ and $x^2D^2=\theta(\theta-1)$.

### Laplace transform
- **Table:**
  - $\mathcal L\{1\}=\frac1s$, $\mathcal L\{t^n\}=\frac{n!}{s^{n+1}}$, $\mathcal L\{e^{at}\}=\frac{1}{s-a}$
  - $\mathcal L\{\sin at\}=\frac{a}{s^2+a^2}$, $\mathcal L\{\cos at\}=\frac{s}{s^2+a^2}$
  - $\mathcal L\{\sinh at\}=\frac{a}{s^2-a^2}$, $\mathcal L\{\cosh at\}=\frac{s}{s^2-a^2}$
  - $\mathcal L\{u(t-a)\}=\frac{e^{-as}}{s}$, $\mathcal L\{\delta(t)\}=1$
- **First shift:** $\mathcal L\{e^{at}f\}=F(s-a)$, so $\mathcal L\{t^ne^{at}\}=\frac{n!}{(s-a)^{n+1}}$ (BEA Q39, GATE ECE 1997).
- **Inverse with a shift:** for BEA Q23, rewrite the numerator as $s=(s+3)-3$, giving $e^{-3t}(\cos t-3\sin t)$.
- **Second shift:** $\mathcal L\{f(t-a)u(t-a)\}=e^{-as}F(s)$ (GATE ECE 1999). A pulse is $k[u(t)-u(t-c)]$, giving $\frac ks(1-e^{-cs})$ (BEA Q22).
- **Change of scale:** $\mathcal L\{f(at)\}=\frac1aF(s/a)$.
- **Multiplication by $t$:** $\mathcal L\{tf\}=-F'(s)$, e.g. $\mathcal L\{t\sin 3t\}=\frac{6s}{(s^2+9)^2}$.
- **Division by $t$:** $\mathcal L\{f/t\}=\int_s^\infty F(u)du$, e.g. $\mathcal L\{\frac{1-e^t}{t}\}=\ln\frac{s-1}{s}$.
- **Derivatives:** $\mathcal L\{f'\}=sF-f(0)$, $\mathcal L\{f''\}=s^2F-sf(0)-f'(0)$.
- **Integral:** $\mathcal L\{\int_0^tf\}=F/s$.
- **Convolution:** $\mathcal L\{f*g\}=F(s)G(s)$ (GATE ECE 2026: $\frac{e^{-2s}}{s}\cdot\frac1{s^2}$).
- **Periodic $f$ with period $T$:** $\frac{1}{1-e^{-sT}}\int_0^Te^{-st}f\,dt$.
- **IVT/FVT:**
  - $f(0^+)=\lim_{s\to\infty}sF(s)$
  - $f(\infty)=\lim_{s\to0}sF(s)$, valid **only if** all poles of $sF(s)$ lie in the open left half-plane (GATE ECE 2003, 1995, 2006 trap).
- **Inverse tricks:** partial fractions; $\mathcal L^{-1}\{\cot^{-1}(s+1)\}$-type via $-\frac1t\mathcal L^{-1}\{F'(s)\}$.
- **Existence:** piecewise continuous and of exponential order. $e^{(a+2)t+5}$ needs $\operatorname{Re}s>a+2$.

### Fourier series
- **On $(-\pi,\pi)$:** $f=\frac{a_0}{2}+\sum(a_n\cos nx+b_n\sin nx)$ with $a_n=\frac1\pi\int_{-\pi}^{\pi}f\cos nx$ and $b_n=\frac1\pi\int_{-\pi}^{\pi}f\sin nx$.
- **On $(-l,l)$:** replace $nx$ by $\frac{n\pi x}{l}$ and the factor $\frac1\pi$ by $\frac1l$.
- **Parity:** an even $f$ has only cosine terms ($b_n=0$); an odd $f$ has only sine terms ($a_0=a_n=0$).
- **Standard results:**
  - $x$ on $(-\pi,\pi)$: $2\sum\frac{(-1)^{n+1}}{n}\sin nx$ (BEA Q24)
  - $x^2$ on $(-\pi,\pi)$: $\frac{\pi^2}{3}+4\sum\frac{(-1)^n}{n^2}\cos nx$, giving $\sum\frac1{n^2}=\frac{\pi^2}{6}$
  - $|x|$: $\frac\pi2-\frac4\pi\sum_{\text{odd}}\frac{\cos nx}{n^2}$
- **Half-range on $(0,l)$:**
  - cosine series: $a_n=\frac2l\int_0^lf\cos\frac{n\pi x}{l}dx$
  - sine series: $b_n=\frac2l\int_0^lf\sin\frac{n\pi x}{l}dx$
  - Example: $x^2$ on $(0,1)$ gives $a_n=\frac{4(-1)^n}{n^2\pi^2}$ (BEA Q25).
- **Dirichlet:** at a jump the series converges to the average $\frac{f(x^+)+f(x^-)}{2}$.
- **Parseval:** $\frac1\pi\int_{-\pi}^{\pi}f^2=\frac{a_0^2}{2}+\sum(a_n^2+b_n^2)$.
- **Complex form:** $c_n=\frac1{2\pi}\int f e^{-inx}$.

### Probability & statistics
- **Basic rules:**
  - $P(A\cup B)=P(A)+P(B)-P(A\cap B)$
  - "At least one" $=1-\prod(1-p_i)$ (BEA Q38)
  - Conditional probability: $P(A|B)=\frac{P(A\cap B)}{P(B)}$
  - Bayes: $P(A_i|B)=\frac{P(A_i)P(B|A_i)}{\sum P(A_j)P(B|A_j)}$
- **Distributions (mean, variance):**

| Distribution | PMF/PDF | Mean | Variance |
|---|---|---|---|
| Binomial | $\binom{n}{r}p^rq^{n-r}$ | $np$ | $npq$ |
| Poisson | $\frac{e^{-\lambda}\lambda^r}{r!}$ | $\lambda$ | $\lambda$ |
| Normal | $z=\frac{x-\mu}{\sigma}$ | $\mu$ | $\sigma^2$ |
| Uniform $(a,b)$ | $\frac{1}{b-a}$ | $\frac{a+b}{2}$ | $\frac{(b-a)^2}{12}$ |
| Exponential | $\lambda e^{-\lambda x}$ | $\frac1\lambda$ | $\frac1{\lambda^2}$ |
| Geometric | — | $\frac1p$ | — |

- **Normal-curve areas:** about 68–95–99.7% within 1, 2 and 3 σ. Binomial tends to Poisson when $n\to\infty$, $p\to0$, $np=\lambda$.
- **Moments:** $E[X^2]=\operatorname{Var}+\mu^2$ (GATE CSE 2017: $E[(X+2)^2]=\lambda+(\lambda+2)^2$), $\operatorname{Var}(aX+b)=a^2\operatorname{Var}X$.
- **Descriptive statistics:**
  - Empirical relation: mode $=3\,$median $-2\,$mean.
  - Positive skew: mean > median > mode. Negative skew: mode > median > mean (BEA Q40).
  - Karl Pearson skewness $=\frac{\text{mean}-\text{mode}}{\sigma}$.
  - Coefficient of variation $=\frac{\sigma}{\bar x}\times100$.
  - Range of $r$ is $[-1,1]$; $r=\pm\sqrt{b_{yx}b_{xy}}$.
  - The regression lines meet at $(\bar x,\bar y)$.

### Trigonometry & logarithm
- **Identities:**
  - $\sin^2+\cos^2=1$, $1+\tan^2=\sec^2$, $1+\cot^2=\csc^2$, so $\frac{\tan^2}{\sec^2}+\frac{\cot^2}{\csc^2}=\sin^2+\cos^2=1$ (BEA Q18)
  - $\sin2A=2\sin A\cos A=\frac{2\tan A}{1+\tan^2A}$
  - $\cos2A=\cos^2A-\sin^2A=\frac{1-\tan^2A}{1+\tan^2A}$
  - $\sin3A=3\sin A-4\sin^3A$, $\cos3A=4\cos^3A-3\cos A$
  - $\tan(A\pm B)=\frac{\tan A\pm\tan B}{1\mp\tan A\tan B}$
  - Compound angles; sum-to-product formulas
- **General solutions:**
  - $\sin\theta=\sin\alpha\Rightarrow\theta=n\pi+(-1)^n\alpha$
  - $\cos\theta=\cos\alpha\Rightarrow\theta=2n\pi\pm\alpha$
  - $\tan\theta=\tan\alpha\Rightarrow\theta=n\pi+\alpha$
  - $\sin^2\theta=\sin^2\alpha$ (likewise $\cos^2$, $\tan^2$) $\Rightarrow\theta=n\pi\pm\alpha$ (BEA Q19)
- **Inverse trig:**
  - $\sin^{-1}x+\cos^{-1}x=\frac\pi2$
  - $\tan^{-1}x+\tan^{-1}y=\tan^{-1}\frac{x+y}{1-xy}$
  - $2\tan^{-1}x=\sin^{-1}\frac{2x}{1+x^2}=\cos^{-1}\frac{1-x^2}{1+x^2}=\tan^{-1}\frac{2x}{1-x^2}$
  - $\tan^{-1}x+\cot^{-1}x=\frac\pi2$
  - The usual trick: put $x=\tan\theta$ (BEA Q21).
- **Triangle:**
  - sine rule $\frac{a}{\sin A}=2R$
  - cosine rule
  - area $=\frac12ab\sin C=\sqrt{s(s-a)(s-b)(s-c)}$
- **Logarithms:**
  - $\log_a(mn)=\log_am+\log_an$, $\log_a m^k=k\log_am$
  - Change of base: $\log_ab=\frac{\ln b}{\ln a}=\frac{1}{\log_ba}$, so $\log_ba\cdot\log_cb\cdot\log_ac=1$ (BEA Q20)
  - $a^{\log_a x}=x$, $a^{\log_b c}=c^{\log_b a}$
  - $\log_{10}e\approx0.4343$, $\ln10\approx2.3026$
  - $\frac{d}{dx}\log_e(\log_ex)=\frac{1}{x\ln x}$ (BEA Q29)

## Patterns & frequency

- **IOE MSc-specific frequency cannot be measured.** No memory-based IOE MSc math paper and no official IOE model paper were found. The only MSc-format math paper found is the BEA 2074 coaching model. That paper follows the syllabus weights almost exactly:

| BEA questions | Topic | Count |
|---|---|---|
| Q18–21 | Trig/log | 4 |
| Q22–25 + Q39 | Transforms | 5 |
| Q26–37 | Calculus | 12 |
| Q38, Q40 | Probability/statistics | 2 |

- **BEA calculus split (12):**

| Area | Count | Questions |
|---|---|---|
| Limits/continuity | 2 | — |
| Differentiation & applications | 3 | — |
| Partial derivatives/Euler | 1 | — |
| Integration incl. Wallis & volume | 4 | — |
| ODE | 2 | IF and variable separable |

- **IOE B.E. EM-II (2081 Ashwin, 2082 Bhadra, 2083 Baisakh):** these papers *always* contain:
  - one Euler's-theorem item (Q1a)
  - one direct Laplace item (multiply/divide by $t$, Q4a)
  - one inverse Laplace item (partial fractions or $\cot^{-1}$, Q4b)
  - one Laplace-ODE initial-value problem (Q12)

  Lagrange multipliers and Jacobians also appear every year. Exact repeats occur, e.g. $\mathcal L\{(1-e^t)/t\}$ in both 2081 and 2083. MSc setters are B.E. faculty, so expect MCQ versions of these items.
- **GATE (comparable MCQ bank):**
  - GATE ECE engineering mathematics has 108 calculus and 52 differential-equation questions on GO-EC (category counts).
  - ExamSIDE lists 16 GATE ECE "Transform Theory" questions from 1987–2026, almost all Laplace. The recurring themes are the final/initial value theorem (and when FVT fails), the shifting theorems, the region of existence, and convolution.
  - Probability items centre on binomial SD, Poisson expectation and normal standardisation.
  - GATE ODE items are mostly "identify the solution or equation from the auxiliary-equation roots".
- **Most likely to recur (inference, not measured):**
  1. Laplace of standard functions with shifting, and inverse Laplace by completing the square or partial fractions
  2. L'Hôpital/standard limits
  3. Definite integrals via odd/even and Wallis properties
  4. Euler's theorem
  5. Integrating factor / ODE type identification
  6. Half-range Fourier coefficients for $x$ and $x^2$
  7. Binomial/Poisson mean and variance, and the skewness relations
  8. Trig general solutions and inverse-trig substitution
  9. Log change of base

## Sources consulted (including dead ends)

| Source | Result |
|---|---|
| pcampus.edu.np MSc-Brochure-2081.pdf | **Used.** Official syllabus, weights, exam rules. No sample questions. |
| ioeagrineer.blogspot.com (2078 curriculum) | **Used.** Same Mathematics-B weights. |
| ioenotes.edu.np/msc-entrance | Exam format only (older 45/50 description). No questions. |
| ioe.promod.com.np/2018/11/ioe-msc-entrance-model-questions.html | **Used.** BEA 2074 scanned model paper (Model 1–3.jpg) read from the images. |
| sjmathtubeofficial.com (EM-II past-question index, Laplace & Euler topic pages, formula library) | **Used.** IOE B.E. topic recurrence 2081–2083. No EM-I/EM-III past-question index was found on the site. |
| subeshyadav.com.np (EM-I, EM-III pages) | **Used.** TU syllabus units. PDFs of past papers are linked (res.cloudinary.com) but were not parsed. |
| gateoverflow.in question pages | **Used.** Verbatim GATE CSE/IT/DA items. Many pages returned partial content, and tag pages mostly list GO-Classes practice items (not used). |
| ec.gateoverflow.in tag/category pages | **Used** for snippets. Long options are truncated, the site is Cloudflare-protected (browser and curl blocked), and individual pages only load sometimes. |
| questions.examside.com (GATE ECE transform theory) | Answer confirmations only. Math is rendered as MathJax SVG with no TeX in the DOM, so the questions could not be copied as text. |
| geeksforgeeks GATE EC Laplace quiz | Options are images, and superscripts are lost in the text. Dead end. |
| Scribd: "SECTION A MSc Entrance MCQs" (992722960) | English-only per description. Dead end for math. |
| Scribd: "IOE Memory Based Sets", "IOE Entrance Past Question 2080", "IOE Full Mock Test" | B.E. entrance (+2 level), not MSc. Previews not extractable. |
| Scribd: "M.sc Entrance 2080/2079 Que" | TU IoST M.A./M.Sc. **Mathematics** entrance, a different exam. Preview not extractable. |
| Scribd: "Math past que" (763175055) | IOE B.E. 2078 Kartik semester paper. Scanned, not extractable. |
| Scribd: NEC model sets 1/2/8, "Nec Past Questions" (BCT) | Previews only. Descriptions list discipline subjects (civil, BCT) with **no engineering-mathematics section**. No NEC-licence math MCQs found. |
| studocu.com IOE MSc brochure/syllabus 2082 | Brochure/syllabus only. |
| edusanjal.com, collegenp.com MSc entrance pages | Notices/syllabus only. No questions. |
| cavestudy.com | B.E. entrance preparation only. No MSc math. |
| reddit r/IOENepal "Msc Entrance 2082" | No question content. |
| nepalieducate, academia.edu | Nothing relevant surfaced in searches. |
