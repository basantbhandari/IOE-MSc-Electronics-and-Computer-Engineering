# Avalon Space, IOE MSc Entrance Preparation: group g07 (Maths classes 42-46, calculus)

- Group: g07
- Classes: 42, 43, 44, 45, 46
- Topics: calculus: ordinary differential equations (first order; second-order linear with constant coefficients) and applications of derivatives (monotonicity, concavity, maxima/minima, Rolle's and mean value theorems, tangents, rate measure). No integration class in this group beyond the derivative of an integral (class 46).
- Channel: Avalon Space (https://www.youtube.com/channel/UCaVvPpO3EuNXD10QzxE_G1g)
- Videos:
  - Class 42: https://www.youtube.com/watch?v=HJhlhZSNOgo (33:01)
  - Class 43: https://www.youtube.com/watch?v=IfRkXjPAICw (52:58)
  - Class 44: https://www.youtube.com/watch?v=G4vsG7Hu9Iw (52:39)
  - Class 45: https://www.youtube.com/watch?v=7FIB6Z7NIK0 (47:22)
  - Class 46: https://www.youtube.com/watch?v=vuLbPWOdIzg (22:16)
- Source of content: the screen only (handwriting on a Word document, read from keyframes). Times are MM:SS in the video.

## Class 42: Ordinary differential equations: variables separable, homogeneous, exact, linear (https://www.youtube.com/watch?v=HJhlhZSNOgo)

Page title on screen: "Ordinary differential Equation (contd.)".

### Notes

**Variables separable**
- Bring all $y$ terms with $dy$ and all $x$ terms with $dx$, then integrate both sides.
- Useful identities used: $1+\cos 2y = 2\cos^2 y$, $1-\cos 2x = 2\sin^2 x$.
- Write the constant as $\ln C$ when the integrals give logarithms, then combine: $\ln A + \ln B = \ln C \Rightarrow AB = C$.

**Homogeneous equations**
- An equation $\dfrac{dy}{dx} = f\!\left(\dfrac{y}{x}\right)$ is called homogeneous.
- Put $y = vx$, so $\dfrac{dy}{dx} = v + x\dfrac{dv}{dx}$; the equation becomes variables separable in $v$ and $x$.

**Exact differential equations**
- $M(x,y)\,dx + N(x,y)\,dy = 0$ is said to be exact if $M\,dx + N\,dy = df(x,y) = 0$; then the solution is $f(x,y) = C$.
- Grouping tricks (exact differentials):
  - $x\,dy + y\,dx = d(xy)$
  - $x\,dx = d\!\left(\dfrac{x^2}{2}\right)$
  - $\dfrac{y\,dx - x\,dy}{y^2} = d\!\left(\dfrac{x}{y}\right)$
  - $\dfrac{y\,dx - x\,dy}{xy} = \dfrac{dx}{x} - \dfrac{dy}{y} = d\left(\ln\dfrac{x}{y}\right)$

**Linear differential equations**
- Form: $\dfrac{dy}{dx} + P\,y = Q$, where $P, Q$ are functions of $x$ alone or constants (should be free from $y$).
- Process: find the integrating factor $\text{I.F.} = e^{\int P\,dx}$.
- Solution: $y \times \text{I.F.} = \displaystyle\int (Q \times \text{I.F.})\,dx + C$.
- To read off $P$, first divide so the coefficient of $\dfrac{dy}{dx}$ is 1.
- Shortcuts used: $e^{\ln f(x)} = f(x)$; $e^{-\ln x} = e^{\ln x^{-1}} = \dfrac{1}{x}$; $e^{2\ln(x+1)} = e^{\ln (x+1)^2} = (x+1)^2$.

### Questions

Q1 [t=02:10] [CLASS] Solve $\dfrac{dy}{dx} = -\dfrac{1+\cos 2y}{1-\cos 2x}$.
Answer: $\tan y - \cot x = C$
Worked: $\dfrac{dy}{dx} = -\dfrac{2\cos^2 y}{2\sin^2 x} \Rightarrow \int \sec^2 y\,dy = -\int \csc^2 x\,dx \Rightarrow \tan y = \cot x + C$.

Q2 [t=02:10] [CLASS] Solve $(xy^2 + x)\,dx + (yx^2 + y)\,dy = 0$.
Answer: $(1+x^2)(1+y^2) = C$
Worked: $x(1+y^2)dx + y(1+x^2)dy = 0 \Rightarrow \int \dfrac{2y\,dy}{1+y^2} = -\int \dfrac{2x\,dx}{1+x^2} \Rightarrow \ln(1+y^2) = -\ln(1+x^2) + \ln C$.

Q3 [t=02:10] [CLASS] Solve $\sec^2 x \tan y\,dx + \sec^2 y \tan x\,dy = 0$.
Answer: $\tan x \tan y = C$
Worked: $\int \dfrac{\sec^2 y}{\tan y}dy = -\int \dfrac{\sec^2 x}{\tan x}dx \Rightarrow \ln(\tan y) = -\ln(\tan x) + \ln C$.

Q4 [t=02:10] [CLASS] Solve $\dfrac{dy}{dx} + 2x = e^{3x}$.
Answer: $y = \dfrac{e^{3x}}{3} - x^2 + C$
Worked: $\int dy = \int (e^{3x} - 2x)\,dx$.

Q5 [t=09:20] [CLASS] Solve $\dfrac{dy}{dx} = \dfrac{y+x}{x}$ (done two ways).
Answer: $y = x\ln(Cx)$ (screen: $y = x\ln(xc)$)
Worked: (homogeneous) $\dfrac{dy}{dx} = \dfrac{y}{x} + 1$; put $y = vx$: $v + x\dfrac{dv}{dx} = v + 1 \Rightarrow \int dv = \int \dfrac{dx}{x} \Rightarrow v = \ln x + \ln C \Rightarrow y = x\ln(Cx)$. (linear, t=20:30) $\dfrac{dy}{dx} + \left(-\dfrac1x\right)y = 1$, $\text{I.F.} = e^{-\int dx/x} = \dfrac1x$, $y\cdot\dfrac1x = \int 1\cdot\dfrac1x\,dx + C = \ln x + \ln C$.

Q6 [t=12:30] [CLASS] Solve $(y+x)\,dx + x\,dy = 0$ (exact).
Answer: $xy + \dfrac{x^2}{2} = C$
Worked: $(x\,dy + y\,dx) + x\,dx = 0 \Rightarrow d(xy) + d\!\left(\dfrac{x^2}{2}\right) = 0$, integrate.

Q7 [t=12:30] [CLASS] Solve $y(1+xy)\,dx - x\,dy = 0$.
Answer: $\dfrac{x}{y} + \dfrac{x^2}{2} = C$
Worked: $y\,dx - x\,dy + xy^2 dx = 0$; divide by $y^2$: $\dfrac{y\,dx - x\,dy}{y^2} + x\,dx = 0 \Rightarrow d\!\left(\dfrac{x}{y}\right) + d\!\left(\dfrac{x^2}{2}\right) = 0$.

Q8 [t=12:30] [CLASS] Solve $y\,dx - x\,dy = xy\,dx$.
Answer: $\ln x - \ln y = x + C$, i.e. $\dfrac{x}{y} = e^{x+C}$
Worked: divide by $xy$: $\int \dfrac{dx}{x} - \int \dfrac{dy}{y} = \int dx$.

Q9 [t=22:30] [CLASS] Solve $\dfrac{dy}{dx} + \dfrac{y}{x} = 1$.
Answer: $y = \dfrac{x}{2} + \dfrac{C}{x}$
Worked: $\text{I.F.} = e^{\int dx/x} = x$; $yx = \int x\,dx + C = \dfrac{x^2}{2} + C$.

Q10 [t=22:30] [CLASS] Solve $\dfrac{dy}{dx} + \dfrac{y}{x} = x^2$.
Answer: $y = \dfrac{x^3}{4} + \dfrac{C}{x}$
Worked: $\text{I.F.} = x$; $yx = \int x^2\cdot x\,dx + C = \dfrac{x^4}{4} + C$.

Q11 [t=22:30] [CLASS] Solve $\dfrac{dy}{dx} + y = e^{-3x}$.
Answer: $y = -\dfrac{1}{2e^{3x}} + \dfrac{C}{e^{x}}$
Worked: $\text{I.F.} = e^{\int 1\,dx} = e^x$; $ye^x = \int e^{-3x}e^x dx + C = \dfrac{e^{-2x}}{-2} + C$.

Q12 [t=22:30] [CLASS] Find the I.F. of $(x+1)\dfrac{dy}{dx} + 2y = \dfrac{e^x}{x+1}$.
Answer: $(x+1)^2$
Worked: $\dfrac{dy}{dx} + \dfrac{2}{x+1}y = \dfrac{e^x}{(x+1)^2}$; $\text{I.F.} = e^{\int \frac{2}{x+1}dx} = e^{2\ln(x+1)} = (x+1)^2$.

Q13 [t=22:30] [CLASS] Find the I.F. of $(x^2-1)\dfrac{dy}{dx} + 2xy = \sin x$.
Answer: $x^2 - 1$
Worked: $P = \dfrac{2x}{x^2-1}$, $\int P\,dx = \ln(x^2-1)$.

Q14 [t=30:30] [CLASS] Find the I.F. of: (a) $\tan x\dfrac{dy}{dx} + y = \sec x$; (b) $x\ln x\dfrac{dy}{dx} + y = \dfrac{2}{x}\ln x$; (c) $\cos^2 x\dfrac{dy}{dx} + y = 1$ (corrected: first written as $\cos^2 y$, the teacher changed it to $\cos^2 x$).
Answer: (a) $\sin x$; (b) $\ln x$; (c) $e^{\tan x}$
Worked: (a) $P = \cot x$, $e^{\int \cot x\,dx} = e^{\ln\sin x}$. (b) $P = \dfrac{1}{x\ln x}$, $\int \dfrac{1/x}{\ln x}dx = \ln(\ln x)$. (c) $P = \sec^2 x$, $e^{\int \sec^2 x\,dx} = e^{\tan x}$.

All answers checked with sympy (`checkodesol` / implicit differentiation); all agree with the teacher.

### Syllabus topic
- Calculus: ordinary differential equations (first order: variables separable, homogeneous, exact, linear).

## Class 43: Second-order linear ODEs with constant coefficients: complementary function and particular integral (https://www.youtube.com/watch?v=IfRkXjPAICw)

Page title on screen: "Ordinary differential Eq^n (contd.)" (annotated PDF).

### Notes

**Recap (side note at top of page)**
- Bernoulli's equation: $\dfrac{dy}{dx} + P\,y = Q\,y^n$; with $n = 0$ it is the linear equation $\dfrac{dy}{dx} + P\,y = Q$.

**Second-order equations: forms**
- Homogeneous: $y'' + P_1 y' + P_2 y = 0$ (1); non-homogeneous: $y'' + P_1 y' + P_2 y = Q(x)$ (2).
- Same as $\dfrac{d^2y}{dx^2} + P_1\dfrac{dy}{dx} + P_2 y = 0$ or $= Q(x)$.
- Operator notation: $\dfrac{d}{dx} = D$, so $(D^2 + P_1 D + P_2)\,y = 0$ and $(D^2 + P_1 D + P_2)\,y = Q(x)$.

**Two types of solutions**
- (1) C.F. (complementary function), also called the general solution; (2) P.I. (particular integral).
- Complete (total) solution $=$ C.F. $+$ P.I.

**General solution (C.F.)** of $(D^2 + P_1 D + P_2)\,y = 0$
- Replace $D$ by $m$: auxiliary equation $m^2 + P_1 m + P_2 = 0$ (a quadratic; "use calculator" for the roots).
- Case 1, roots real and distinct $\alpha, \beta$ ($\alpha \ne \beta$): $y = c_1 e^{\alpha x} + c_2 e^{\beta x}$.
- Case 2, roots real and repeated ($\alpha, \alpha$): $y = (c_1 + c_2 x)\,e^{\alpha x}$.
- Case 3, imaginary roots $\alpha \pm i\beta$: $y = e^{\alpha x}\left[A\cos(\beta x) + B\sin(\beta x)\right]$, or $y = e^{\alpha x}\left[c_1\cos(\beta x) + c_2\sin(\beta x)\right]$.
- Purely imaginary roots $m = \pm 2i$ means $\alpha = 0$, and $e^{0\cdot x} = 1$, so $y = A\cos 2x + B\sin 2x$.

**Particular integral (P.I.)** of $(D^2 + P_1 D + P_2)\,y = Q(x)$
- $\text{P.I.} = \dfrac{1}{D^2 + P_1 D + P_2}\,Q(x)$.
- Rule 1 ($Q = e^{ax}$): $\dfrac{1}{D^2 + P_1 D + P_2}\,e^{ax} = \dfrac{1}{a^2 + P_1 a + P_2}\,e^{ax}$ (put $D = a$).
- Constant term: write $1 = e^{0\cdot x}$ and put $D = 0$.
- Failure case (denominator becomes 0 at $D = a$): multiply by $x$ and differentiate the denominator with respect to $D$: $\dfrac{1}{f(D)}e^{ax} = x\,\dfrac{1}{f'(D)}\,e^{ax}$ (e.g. $\dfrac{1}{D^2 - 3D + 2}e^x = x\,\dfrac{1}{2D - 3}e^x$).
- Rule 2 ($Q = \sin ax$ or $\cos ax$): if $f(D^2)\,y = \sin ax$ then $\text{P.I.} = \dfrac{1}{f(D^2)}\sin ax = \dfrac{1}{f(-a^2)}\sin ax$; likewise $f(D^2)\,y = \cos ax \Rightarrow \text{P.I.} = \dfrac{1}{f(-a^2)}\cos ax$ (replace $D^2$ by $-a^2$).
- Failure case ($f(-a^2) = 0$): $\dfrac{1}{D^2 + a^2}\sin ax = x\,\dfrac{1}{2D}\sin ax$.
- $\dfrac{1}{D}$ means integrate: $\dfrac{1}{D}\sin 2x = \int \sin 2x\,dx = -\dfrac{\cos 2x}{2}$.
- If a linear term in $D$ is left in the denominator after putting $D^2 = -a^2$, multiply top and bottom by the conjugate to get $D^2$ again, e.g. $\dfrac{1}{D + 2} = \dfrac{D - 2}{D^2 - 4}$, then put $D^2 = -a^2$ and finally apply $D$ (differentiate) in the numerator.
- For a sum $Q = Q_1 + Q_2$ take the P.I. of each term separately and add.

### Questions

Q1 [t=18:57] [CLASS] Solution of $(D^2 - 5D + 6)\,y = 0$ (i.e. $y'' - 5y' + 6y = 0$).
Answer: $y = c_1 e^{2x} + c_2 e^{3x}$
Worked: $m^2 - 5m + 6 = 0 \Rightarrow m = 2, 3$.

Q2 [t=18:57] [CLASS] Solution of $(D^2 + 3D + 13)\,y = 0$.
Answer: $y = e^{-3x/2}\left[A\cos\left(\dfrac{\sqrt{43}}{2}x\right) + B\sin\left(\dfrac{\sqrt{43}}{2}x\right)\right]$
Worked: $m^2 + 3m + 13 = 0 \Rightarrow m = -\dfrac32 \pm i\dfrac{\sqrt{43}}{2}$.

Q3 [t=19:52] [CLASS] Solution of $(D^2 + 4D + 4)\,y = 0$.
Answer: $y = (c_1 + c_2 x)\,e^{-2x}$
Worked: $m^2 + 4m + 4 = 0 \Rightarrow m = -2, -2$.

Q4 [t=20:56] [CLASS] Solution of $y'' + 3y' + 2y = 0$.
Answer: $y = c_1 e^{-x} + c_2 e^{-2x}$

Q5 [t=20:56] [CLASS] Solution of $y'' + 4y = 0$.
Answer: $y = A\cos 2x + B\sin 2x$
Worked: $m^2 = -4 \Rightarrow m = 0 \pm 2i$, so $\alpha = 0$, $\beta = 2$ and $e^{0x} = 1$.

Q6 [t=20:56] [CLASS] Solution of $y'' + 6y' + 25y = 0$.
Answer: $y = e^{-3x}\left[A\cos 4x + B\sin 4x\right]$
Worked: $m = \dfrac{-6 \pm \sqrt{36 - 100}}{2} = \dfrac{-6 \pm 8i}{2} = -3 \pm 4i$.

Q7 [t=20:56] [CLASS] Solution of $y'' + 2y' + y = 0$.
Answer: $y = (c_1 x + c_2)\,e^{-x}$, or $(c_1 + c_2 x)\,e^{-x}$

Q8 [t=20:56] [CLASS] Solution of $(D + 3)^2\,y = 0$.
Answer: $y = (c_1 x + c_2)\,e^{-3x}$, or $(c_1 + c_2 x)\,e^{-3x}$

Q9 [t=29:48] [CLASS] P.I. of $(D^2 + D + 1)\,y = e^{2x}$.
Answer: $\dfrac{e^{2x}}{7}$
Worked: $\dfrac{1}{2^2 + 2 + 1}e^{2x}$.

Q10 [t=31:08] [CLASS] P.I. of $(D^2 + D + 1)\,y = \cosh x$.
Answer: $\dfrac12\left(\dfrac{e^x}{3} + e^{-x}\right)$
Worked: $\cosh x = \dfrac{e^x + e^{-x}}{2}$; $\dfrac12\left[\dfrac{1}{1^2 + 1 + 1}e^x + \dfrac{1}{(-1)^2 - 1 + 1}e^{-x}\right]$.

Q11 [t=33:48] [CLASS] P.I. of $(D^2 - 3D + 2)\,y = e^x$.
Answer: $-x e^x$ (screen: $\dfrac{xe^x}{-1}$)
Worked: $D = 1$ makes the denominator 0, so $\text{P.I.} = x\,\dfrac{1}{2D - 3}e^x = x\,\dfrac{1}{2\cdot 1 - 3}e^x$.

Q12 [t=37:00] [CLASS] P.I. of $(D^2 - 4)\,y = \sin 2x$.
Answer: $-\dfrac{\sin 2x}{8}$
Worked: $\dfrac{1}{-2^2 - 4}\sin 2x$.

Q13 [t=40:24] [CLASS] P.I. of $(D^2 + 4)\,y = \sin 2x$.
Answer: $-\dfrac{x\cos 2x}{4}$
Worked: $-2^2 + 4 = 0$ (fails), so $x\,\dfrac{1}{2D}\sin 2x = \dfrac{x}{2}\int \sin 2x\,dx = \dfrac{x}{2}\cdot\dfrac{-\cos 2x}{2}$.

Q14 [t=42:28] [CLASS] P.I. of $(D^2 + 9)\,y = e^x + \sin 3x$.
Answer: $\dfrac{e^x}{10} - \dfrac{x\cos 3x}{6}$
Worked: $\dfrac{1}{D^2 + 9}e^x + \dfrac{1}{D^2 + 9}\sin 3x = \dfrac{e^x}{10} + x\,\dfrac{1}{2D}\sin 3x = \dfrac{e^x}{10} + \dfrac{x}{2}\cdot\dfrac{-\cos 3x}{3}$.

Q15 [t=47:24] [CLASS] P.I. of $(D^2 + 2D + 5)\,y = \sin x$.
Answer: $-\dfrac{1}{10}(\cos x - 2\sin x)$
Worked: $D^2 \to -1^2$: $\dfrac{1}{2D + 4}\sin x = \dfrac12\cdot\dfrac{D - 2}{(D + 2)(D - 2)}\sin x = \dfrac12 (D - 2)\dfrac{1}{-1^2 - 4}\sin x = -\dfrac{1}{10}(D - 2)\sin x$. (The teacher first wrote $-\dfrac{1}{10}[x - 2\sin x]$, then corrected it to $-\dfrac{1}{10}(\cos x - 2\sin x)$, since $D\sin x = \cos x$.)

Q16 [t=50:52] [CLASS] P.I. of $(D^2 + D + 1)\,y = \sin 2x$.
Answer: $-\dfrac{1}{13}(2\cos 2x + 3\sin 2x)$
Worked: $\dfrac{1}{-4 + D + 1}\sin 2x = \dfrac{1}{D - 3}\sin 2x = \dfrac{(D + 3)}{D^2 - 9}\sin 2x = (D + 3)\dfrac{1}{-4 - 9}\sin 2x$.

Q17 [t=52:52] [CLASS] P.I. of $(D^2 - 5D + 6)\,y = 1 + e^{3x}$.
Answer (screen): $1 + xe^{3x}$. Answer (mine): $\dfrac16 + xe^{3x}$.
Worked: $\dfrac{1}{D^2 - 5D + 6}e^{0\cdot x} + \dfrac{1}{D^2 - 5D + 6}e^{3x} = \dfrac{1}{0 - 5\cdot 0 + 6} + x\,\dfrac{1}{2D - 5}e^{3x} = \dfrac16 + x\,\dfrac{1}{2\cdot 3 - 5}e^{3x}$. The teacher's own line shows $\dfrac16 + x\cdot\dfrac{1}{2\cdot3-5}e^{3x}$ but the final line drops the $\dfrac16$ and writes $1$. $\dfrac16$ is right: putting $y = 1 + xe^{3x}$ into the left side gives $6 + e^{3x}$, not $1 + e^{3x}$.

All answers checked with sympy (`dsolve` for C.F., substitution for P.I.). Only disagreement: Q17 (slip in the final line).

### Syllabus topic
- Calculus: ordinary differential equations (second-order linear, constant coefficients: auxiliary equation, C.F., P.I. by the operator method).

## Class 44: Applications of derivatives: increasing/decreasing functions, stationary points (https://www.youtube.com/watch?v=G4vsG7Hu9Iw)

Page title on screen: "Calculus (Application of derivatives)".

### Notes

**Overview (side list at start)**
- Calculus part of the syllabus (about 12 questions): limits, continuity, derivatives, anti-derivatives, definite integrals, applications, ODE, partial derivatives.
- Applications of derivatives to cover: (1) increasing, decreasing, concave up/down; (2) maxima, minima, rate measure; (3) Rolle's and mean value theorems.

**Increasing and decreasing test**
- If $f'(x) > 0$ for all $x$ on an interval $I$, then $f(x)$ is increasing ($\uparrow$) on $I$.
- If $f'(x) < 0$ for all $x$ on $I$, then $f(x)$ is decreasing ($\downarrow$) on $I$.
- The points where $f'(x) = 0$ are called stationary points.
- $y' > 0$: strictly increasing; $y' \ge 0$: non-decreasing (increasing in the wide sense).
- Absolute value: $|x| = x$ if $x > 0$, $-x$ if $x < 0$; split $|ax + b|$ at $ax + b = 0$ and differentiate each piece.

**Sign rule (wavy-curve rule)**
- For $f(x) = (x - a)(x - b)(x - c)(x - d)$ with $a < b < c < d$, the sign is $+$ on the far right and alternates across each root: $+$ on $(-\infty, a)$, $-$ on $(a, b)$, $+$ on $(b, c)$, $-$ on $(c, d)$, $+$ on $(d, \infty)$. With three factors $(x-a)(x-b)(x-c)$: $-, +, -, +$ from left to right.
- Write each factor as $(x - \text{root})$, e.g. $(x + 3) = (x - (-3))$.

### Questions

Q1 [t=09:04] [CLASS] $y = 2x + 3$ is increasing on?
Answer: $(-\infty, \infty)$
Worked: $\dfrac{dy}{dx} = 2 > 0$.

Q2 [t=09:04] [CLASS] $y = |x - 1|$ is increasing on? decreasing on?
Answer: increasing on $(1, \infty)$, decreasing on $(-\infty, 1)$
Worked: $y = x - 1$ if $x - 1 > 0$, $-(x - 1)$ if $x - 1 < 0$; $\dfrac{dy}{dx} = 1$ if $x > 1$, $-1$ if $x < 1$ (V-shaped graph with vertex at 1).

Q3 [t=09:04] [CLASS] $y = f(x) = |2x - 1|$ is increasing on? decreasing on?
Answer: increasing on $\left(\tfrac12, \infty\right)$, decreasing on $\left(-\infty, \tfrac12\right)$
Worked: $2x - 1 = 0 \Rightarrow x = \tfrac12$; $\dfrac{dy}{dx} = 2$ if $x > \tfrac12$, $-2$ if $x < \tfrac12$.

Q4 [t=23:45] [CLASS] (side problem, from a student) $y = |x| + |2x - 1|$ on $(-\infty, 0)$ [partly illegible: the full question was erased].
Answer: on $(-\infty, 0)$, $y = -x - (2x - 1) = -3x + 1$, $y' = -3 < 0$, so decreasing there.

Q5 [t=23:45] [CLASS] $y = x - \tan^{-1}x$ is increasing on: a) $(1, 3)$ b) $(2, 3)$ c) $(4, 6)$ d) $(1, 6)$
Answer: d) $(1, 6)$
Worked: $\dfrac{dy}{dx} = 1 - \dfrac{1}{1 + x^2} = \dfrac{x^2}{1 + x^2} \ge 0$, so $y$ increases everywhere; every option is an interval of increase and the teacher picks the widest one, $(1, 6)$, which contains all the others.

Q6 [t=35:08] [CLASS] $y = x^2 + 2x + 3$ is increasing on? decreasing on?
Answer: increasing on $(-1, \infty)$, decreasing on $(-\infty, -1)$
Worked: $\dfrac{dy}{dx} = 2x + 2 = 2(x + 1) = 0 \Rightarrow x = -1$; $y' < 0$ left of $-1$, $y' > 0$ right of $-1$.

Q7 [t=44:04] [CLASS] $y = f(x) = 2x^3 - 15x^2 + 36x + 5$ is increasing on? decreasing on?
Answer: increasing on $(-\infty, 2) \cup (3, \infty)$, decreasing on $(2, 3)$
Worked: $\dfrac{dy}{dx} = 6x^2 - 30x + 36 = 6(x^2 - 5x + 6) = 6(x - 2)(x - 3)$; stationary points 2, 3; signs $+, -, +$.

Q8 [t=45:40] [CLASS] Sign of $f(x) = (x - 2)(x + 3)$.
Answer: $+$ on $(-\infty, -3)$, $-$ on $(-3, 2)$, $+$ on $(2, \infty)$
Worked: $(x + 3) = (x - (-3))$; roots $-3, 2$.

Q9 [t=47:40] [CLASS] Stationary points of $y = f(x) = x^4 - 8x^3 + 18x^2 + 24$ are at:
Answer: $x = 0$, $x = 3$
Worked: $\dfrac{dy}{dx} = 4x^3 - 24x^2 + 36x = 4x(x^2 - 6x + 9) = 4x(x - 3)^2 = 0$.

Q10 [t=49:28] [CLASS] Stationary points of $y = x^x$ ($x > 0$) are:
Answer: $x = \dfrac1e$
Worked: $\ln y = x\ln x \Rightarrow \dfrac{dy}{dx} = x^x(1 + \ln x) = 0 \Rightarrow \ln x = -1 \Rightarrow x = e^{-1}$. Side remark: hence $\int x^x(1 + \ln x)\,dx = x^x + C$.

All answers checked with sympy (`solve_univariate_inequality`, `solve`); all agree with the teacher.

### Syllabus topic
- Calculus: applications of derivatives (monotonicity, stationary points).
- Off-syllabus: at t=27:28 a student's rational inequality $\frac{x(x+2)}{x-1} \le 0$ (algebra) was worked on the side; skipped.

## Class 45: Concavity, maxima and minima, Rolle's theorem and Lagrange's mean value theorem (https://www.youtube.com/watch?v=7FIB6Z7NIK0)

Handwriting on blank slides (PowerPoint pen). First 0:00-0:30 is the channel intro.

### Notes

**Concave up and concave down**
- Test: if $f''(x) > 0$ for all $x$ on an interval $I$, then $f(x)$ is concave up (CU) on $I$; if $f''(x) < 0$ for all $x$ on $I$, then $f(x)$ is concave down (CD) on $I$.
- The point where the concavity changes is called an inflection point (I.P.). At an I.P. we have $f''(x) = 0$.
- If $f''$ does not change sign at a root of $f''(x) = 0$ (e.g. $f'' = 12x^2$), there is no I.P.
- Quadratic shortcut: $f(x) = ax^2 + bx + c$ is CU (cup shape) if $a > 0$ and CD (cap shape) if $a < 0$, on $(-\infty, \infty)$.

**Maxima and minima**
- $|2 - x| \ge 0$: an absolute value has minimum 0; its maximum does not exist.
- Use identities to get a single sine: $\sin x\cos x = \tfrac12\sin 2x$, and $\sin^4 x + \cos^4 x = (\sin^2 x + \cos^2 x)^2 - 2\sin^2 x\cos^2 x = 1 - \tfrac12\sin^2 2x$; then use $-1 \le \sin \le 1$ and $0 \le \sin^2 \le 1$.
- Note: $f(x) = a\sin x + b\cos x$ has maximum $\sqrt{a^2 + b^2}$ and minimum $-\sqrt{a^2 + b^2}$.
- On a closed interval $[a, b]$: if $f'(x) > 0$ on the interval ($f$ increasing), min $= f(a)$ and max $= f(b)$.

**Rolle's theorem and Lagrange's mean value theorem**
- Rolle's theorem: if $f(x)$ is continuous on $[a, b]$, differentiable in $(a, b)$ and $f(a) = f(b)$, then there exists at least a point $c \in (a, b)$ such that $f'(c) = 0$ (horizontal tangent).
- Lagrange's mean value theorem (LMVT): if $f(x)$ is continuous on $[a, b]$ and differentiable in $(a, b)$, then there exists at least a point $c \in (a, b)$ such that $f'(c) = \dfrac{f(b) - f(a)}{b - a}$ $\left(= \dfrac{f(a) - f(b)}{a - b}\right)$: tangent at $c$ parallel to the chord.
- Always check the hypotheses first; if they fail (e.g. a discontinuity in the interval) the answer is "does not exist".

### Questions

Q1 [t=05:04] [CLASS] $f(x) = 2x^2 + 6x + 9$ is concave up on?
Answer: $(-\infty, \infty)$
Worked: $f''(x) = 4 > 0$.

Q2 [t=05:04] [CLASS] $f(x) = 6x - 5x^2 + 2$ is concave down on?
Answer: $(-\infty, \infty)$
Worked: $f''(x) = -10 < 0$ (also: leading coefficient $a < 0$).

Q3 [t=05:04] [CLASS] $f(x) = x^3 + 3x^2 + 5$ is concave up on? concave down on?
Answer: CU on $(-1, \infty)$, CD on $(-\infty, -1)$; I.P. at $x = -1$
Worked: $f'(x) = 3x^2 + 6x$, $f''(x) = 6x + 6 = 6(x + 1) = 0 \Rightarrow x = -1$.

Q4 [t=05:04] [CLASS] $f(x) = x^4 - 8x^3 + 18x^2 - 24x$ is concave up on? concave down on?
Answer: CU on $(-\infty, 1) \cup (3, \infty)$, CD on $(1, 3)$; I.P. are $x = 1$, $x = 3$
Worked: $f'(x) = 4x^3 - 24x^2 + 36x - 24$ (screen shows $4x^3 - 24x^2 + 36x$, the constant is dropped; it does not affect $f''$), $f''(x) = 12x^2 - 48x + 36 = 12(x^2 - 4x + 3) = 12(x - 3)(x - 1)$.

Q5 [t=05:04] [CLASS] Inflection points of $x^4 + x + 1$ are:
Answer: no I.P.
Worked: $f'(x) = 4x^3 + 1$, $f''(x) = 12x^2 = 0 \Rightarrow x = 0$, but $f'' > 0$ on both sides (CU, CU).

Q6 [t=17:20] [CLASS] Minimum and maximum values of $f(x) = |2 - x|$ are:
Answer: minimum $= 0$, maximum does not exist

Q7 [t=17:20] [CLASS] Minimum and maximum values of $f(x) = \sin x\cos x$ are:
Answer: max $= \tfrac12$, min $= -\tfrac12$
Worked: $\tfrac12(2\sin x\cos x) = \tfrac12\sin 2x$.

Q8 [t=17:20] [CLASS] Minimum and maximum values of $f(x) = \sin^4 x + \cos^4 x$ are:
Answer: max $= 1$, min $= \tfrac12$
Worked: $f = 1 - \tfrac12(2\sin x\cos x)^2 = 1 - \tfrac12\sin^2 2x$; max $= 1 - \tfrac12\cdot 0$, min $= 1 - \tfrac12\cdot 1$.

Q9 [t=17:20] [CLASS] Minimum and maximum values of $f(x) = 3\sin x + 4\cos x$ are:
Answer: $+5$ and $-5$
Worked: $\pm\sqrt{3^2 + 4^2}$.

Q10 [t=17:20] [CLASS] Minimum and maximum values of $f(x) = 3\cos x - 4\sin x$ are:
Answer (mine): max $= 5$, min $= -5$ (screen: the arrow from the $\pm 5$ of Q9 points to this one, no separate answer written)

Q11 [t=17:20] [CLASS] Minimum and maximum values of $f(x) = 2\sin x$ are:
Answer: max $= 2$, min $= -2$

Q12 [t=27:20] [CLASS] Min and max of $f(x) = x^2 + 1$ on $[1, 2]$.
Answer: min $= f(1) = 2$, max $= f(2) = 5$
Worked: $f'(x) = 2x > 0$ on $[1, 2]$, so $f$ is increasing.

Q13 [t=27:20] [CLASS] Min and max of $f(x) = x^2 + 2x + 3$ on $[2, 3]$.
Answer: min $= f(2) = 11$, max $= f(3) = 18$
Worked: $f'(x) = 2x + 2 > 0$ on $[2, 3]$.

Q14 [t=27:20] [CLASS] Min and max of $f(x) = x^2\ln x$ on $[1, e]$.
Answer: min $= f(1) = 0$, max $= f(e) = e^2$
Worked: $f'(x) = 2x\ln x + x^2\cdot\dfrac1x = 2x\ln x + x > 0$ on $[1, e]$.

Q15 [t=38:10] [CLASS] Value of $c$ given by Rolle's theorem for $f(x) = x^2 + 2$ on $[-2, 2]$ is:
Answer: $c = 0$
Worked: $f'(x) = 2x = 0 \Rightarrow x = 0$.

Q16 [t=38:10] [CLASS] Value of $c$ given by Rolle's theorem for $f(x) = e^x\sin x$ on $[0, \pi]$.
Answer: $c = \dfrac{3\pi}{4}$
Worked: $f'(x) = e^x\cos x + e^x\sin x = e^x(\sin x + \cos x) = 0$; $e^x \ne 0$, so $\sin x = -\cos x \Rightarrow x = \dfrac{3\pi}{4} \in (0, \pi)$ ($\sin\frac{3\pi}{4} = \frac{1}{\sqrt2}$, $\cos\frac{3\pi}{4} = -\frac{1}{\sqrt2}$).

Q17 [t=38:10] [CLASS] Value of $c$ given by LMVT for $f(x) = x^2 + x + 1$ on $[0, 2]$.
Answer: $c = 1$
Worked: $f'(x) = 2x + 1$; $2c + 1 = \dfrac{f(2) - f(0)}{2 - 0} = \dfrac{7 - 1}{2} = 3$.

Q18 [t=38:10] [CLASS] Value of $c$ given by Rolle's theorem for $f(x) = \tan x$ on $[0, \pi]$ is:
Answer: does not exist (pick the option "does not exist")
Worked: check the hypotheses: $f(\pi/2) = \infty$, so $\tan x$ is not continuous on $[0, \pi]$ and Rolle's theorem does not apply.

All answers checked with sympy/numpy (`solve_univariate_inequality`, `minimum`/`maximum`, `solveset`, numeric max/min of the trig functions); all agree with the teacher.

### Syllabus topic
- Calculus: applications of derivatives (concavity and inflection points, maxima and minima, Rolle's theorem, Lagrange's mean value theorem).

## Class 46: Applications of derivatives (practice): tangents, inflection points, derivative of an integral, stationary points, rate measure (https://www.youtube.com/watch?v=vuLbPWOdIzg)

Handwriting on blank slides (PowerPoint pen).

### Notes

**Tangents**
- Tangent parallel to the $x$-axis means $\dfrac{dy}{dx} = 0$ (horizontal tangent at the top of a curve).
- For an implicit curve differentiate implicitly, e.g. $x^2 + y^2 - 2x - 3 = 0 \Rightarrow \dfrac{dy}{dx} = -\dfrac{2x - 2}{2y}$.

**Derivative of an integral with variable upper limit**
- $\dfrac{d}{dx}\left(\displaystyle\int_a^x f(t)\,dt\right) = f(x)$.
- Examples: $\dfrac{d}{dx}\displaystyle\int_1^x \dfrac{1}{1 + t^2}\,dt = \dfrac{1}{1 + x^2}$; $\dfrac{d}{dx}\displaystyle\int_1^x \sin t\,dt = \sin x$.
- The slope of the tangent to $y = f(x)$ at $x = x_0$ is $f'(x_0)$.

**Maximum at a given point**
- If $f$ has a maximum (or minimum) at $x = x_0$ then $f'(x_0) = 0$; use it to find an unknown constant.

**Rate measure**
- $\dfrac{dy}{dt}$ = rate of change of $y$ with respect to $t$; $\dfrac{dA}{dt}$ = rate of change of area with respect to time $t$.
- Sphere: $V = \tfrac43\pi r^3 \Rightarrow \dfrac{dV}{dt} = 4\pi r^2\dfrac{dr}{dt}$.
- Equilateral triangle of side $a$: $A = \dfrac{\sqrt3}{4}a^2$ (from Heron: $s = \dfrac{3a}{2}$, $\Delta = \sqrt{s(s-a)(s-b)(s-c)} = \sqrt{\dfrac{3a}{2}\cdot\dfrac a2\cdot\dfrac a2\cdot\dfrac a2} = \dfrac{\sqrt3 a^2}{4}$), so $\dfrac{dA}{dt} = \dfrac{\sqrt3}{4}\cdot 2a\,\dfrac{da}{dt}$.

**Calculus syllabus recap (on screen)**
- Limit, continuity; derivative, partial derivative; antiderivative; definite integrals; application of definite integrals; ODE; application of derivatives: about 12 questions.

### Questions

Q1 [t=04:15] [CLASS] Tangent to $x^2 + y^2 - 2x - 3 = 0$ is parallel to the $x$-axis at the point:
Answer: $(1, \pm 2)$
Worked: $\dfrac{dy}{dx} = -\dfrac{2x - 2}{2y} = 0 \Rightarrow x = 1$; $1 + y^2 - 2 - 3 = 0 \Rightarrow y^2 = 4 \Rightarrow y = \pm 2$. (The teacher first wrote $y^2 = 2$, $y = \pm\sqrt2$, then corrected it to $y^2 = 4$.)

Q2 [t=04:15] [CLASS] I.P. of $f(x) = x^3 + 3x^2 - 9x + 2$.
Answer: $x = -1$
Worked: $f'(x) = 3x^2 + 6x - 9$, $f''(x) = 6x + 6 = 6(x + 1) = 0 \Rightarrow x = -1$; $f'' < 0$ (CD) to the left and $f'' > 0$ (CU) to the right, so the concavity changes.

Q3 [t=04:15] [CLASS] Slope of the tangent to the curve $\displaystyle\int_0^x \frac{dt}{1 + t^3}$ at $x = 1$ is:
Answer: $\dfrac12$
Worked: $f(x) = \displaystyle\int_0^x \frac{1}{1 + t^3}dt \Rightarrow f'(x) = \dfrac{1}{1 + x^3}$; at $x = 1$: $\dfrac{1}{1 + 1}$. (The statement was first written with $1 + x^2$ and changed to $1 + x^3$; the answer is $\tfrac12$ either way.)

Q4 [t=13:15] [CLASS] Let $f(x) = x^4 - 62x^2 + ax$; $f(x)$ has a maximum value at $x = 1$. Then the value of $a$ is?
Answer: $a = 120$
Worked: $f'(x) = 4x^3 - 124x + a$; $f'(1) = 4 - 124 + a = 0$. (Check: $f''(1) = 12 - 124 < 0$, so it is a maximum.)

Q5 [t=19:10] [CLASS] Stationary point of $\dfrac{\ln x}{x}$ ($x > 0$):
Answer: $x = e$
Worked: $f'(x) = \dfrac{x\cdot\frac1x - \ln x\cdot 1}{x^2} = 0 \Rightarrow 1 - \ln x = 0 \Rightarrow \ln x = 1$.

Q6 [t=20:00] [CLASS] If the rate of change of the volume of a sphere is equal to the rate of change of its radius, then the radius is:
Answer: $r = \dfrac{1}{2\sqrt\pi}$
Worked: $\dfrac{d}{dt}\left(\tfrac43\pi r^3\right) = \dfrac{dr}{dt} \Rightarrow \tfrac43\pi\cdot 3r^2\dfrac{dr}{dt} = \dfrac{dr}{dt} \Rightarrow r^2 = \dfrac{1}{4\pi}$.

Q7 [t=20:00] [CLASS] The side of an equilateral triangle is increasing at the rate of 2 cm/sec. Then its rate of change of area when the side length is 5 cm = ?
Answer: $5\sqrt3$ cm$^2$/sec
Worked: $A = \dfrac{\sqrt3}{4}a^2 \Rightarrow \dfrac{dA}{dt} = \dfrac{\sqrt3}{4}\cdot 2a\dfrac{da}{dt} = \dfrac{\sqrt3}{4}\cdot 2\cdot 5\cdot 2$.

All answers checked with sympy; all agree with the teacher.

### Syllabus topic
- Calculus: applications of derivatives (tangents, inflection points, stationary points, maxima, rate measure); derivative of a definite integral with variable limit (fundamental theorem of calculus).

