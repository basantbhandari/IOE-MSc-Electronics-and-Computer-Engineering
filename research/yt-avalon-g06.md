# Avalon Space, IOE MSc Entrance Preparation: Mathematics classes 37-41 (Calculus)

- Group: g06
- Classes: 37, 38, 39, 40, 41
- Topics: Calculus (integration, area under curves, ordinary differential equations)
- Channel: Avalon Space (https://www.youtube.com/channel/UCaVvPpO3EuNXD10QzxE_G1g)
- Videos:
  - Class 37: https://www.youtube.com/watch?v=MK9d1Rp6-eo (33:20)
  - Class 38: https://www.youtube.com/watch?v=pWLhyvkckdc (27:06)
  - Class 39: https://www.youtube.com/watch?v=qktOEYWr1tA (34:30)
  - Class 40: https://www.youtube.com/watch?v=rNam8l5IiRY (31:39)
  - Class 41: https://www.youtube.com/watch?v=WDcE4cIkICo (34:48)
- Method: board frames read every 40 s for classes 37-39; for classes 40-41, the full board just
  before each erase (plus extra frames where needed). Speech not used.
  Answers marked "(mine)" were computed by me and checked with sympy.
- No question in this group is labelled on screen as an old IOE MSc question; all are CLASS.

## Class 37: Integration (contd.): partial fractions, substitution, intro to definite integrals (https://www.youtube.com/watch?v=MK9d1Rp6-eo)

**Syllabus topic**: Calculus: indefinite and definite integration.

### Notes

Partial fractions (linear factors)
- $\frac{1}{(x-a)(x-b)} = \frac{1}{a-b}\left(\frac{1}{x-a}-\frac{1}{x-b}\right)$; e.g. $\frac{1}{(x-3)(x-2)} = \frac{1}{x-3}-\frac{1}{x-2}$.
- Shortcut: $\int \frac{dx}{x(x+k)} = \frac{1}{k}\ln\left(\frac{x}{x+k}\right)+C$, and $\int \frac{dx}{(x+a)(x+b)} = \frac{1}{b-a}\ln\left(\frac{x+a}{x+b}\right)+C$.
- Partial fractions in $x^2$: $\frac{1}{(x^2+4)(x^2+9)} = \frac{1}{5}\left(\frac{1}{x^2+4}-\frac{1}{x^2+9}\right)$, then use $\int\frac{dx}{x^2+a^2} = \frac{1}{a}\tan^{-1}\frac{x}{a}$.
- Boxed rule: $\int \frac{1}{ax+b}\,dx = \frac{\ln(ax+b)}{a}+C$.

Algebraic tricks
- Add and subtract in the numerator: $\frac{x+3}{x+4} = \frac{x+4-1}{x+4} = 1-\frac{1}{x+4}$.
- Inverse-trig simplifications: $\cos^{-1}\left(\frac{1-\tan^2 x}{1+\tan^2 x}\right) = 2\tan^{-1}(\tan x) = 2x$ (boxed as $\cos^{-1}\frac{1-x^2}{1+x^2} = 2\tan^{-1}x$); $\sin^{-1}(\cos x) = \sin^{-1}\left(\sin(\tfrac{\pi}{2}-x)\right) = \tfrac{\pi}{2}-x$.
- $e^{x\ln a} = e^{\ln a^x} = a^x$, so $e^{x\ln a}e^x = (ae)^x$ and $\int (ae)^x dx = \frac{(ae)^x}{\ln(ae)}+C$.

Substitution / standard forms (boxed)
- $\int e^{f(x)} f'(x)\,dx = e^{f(x)}+C$.
- $\int f(g(x))\,g'(x)\,dx = $ (integral of $f$ at $g(x)$) $+C$.
- $\int a^{f(x)} f'(x)\,dx = \frac{a^{f(x)}}{\ln a}+C$.
- For $\int[\frac{1}{\ln x}-\frac{1}{(\ln x)^2}]dx$: put $\ln x = y$, $x=e^y$, $dx = x\,dy = e^y dy$, giving $\int e^y(\frac1y-\frac1{y^2})dy = e^y\cdot\frac1y$ (form $\int e^y[f+f']dy = e^y f$).
- Integration by parts result used: $\int x e^{x}dx = xe^x - e^x$; $\int x e^{2x}dx = x\frac{e^{2x}}{2} - \frac{e^{2x}}{4}$.

Definite integral
- $\int_a^b f(x)\,dx = [F(x)]_a^b = F(b)-F(a)$.
- $\int_a^b \frac{\ln x}{x}dx = \left[\frac{(\ln x)^2}{2}\right]_a^b = \frac{(\ln b)^2-(\ln a)^2}{2} = \frac12(\ln b+\ln a)(\ln b-\ln a) = \frac12\ln(ab)\ln\left(\frac ba\right)$.
- Reminder written: $\ln b^2 = 2\ln b$ but $(\ln b)^2 = \ln b\cdot\ln b$.

### Questions

Q1 [t=00:40] [CLASS] $\int \frac{dx}{x^2-5x+6}$
Answer: $\ln\left(\frac{x-3}{x-2}\right)+C$
Worked: $x^2-5x+6=(x-3)(x-2)$; $\int(\frac{1}{x-3}-\frac{1}{x-2})dx = \ln(x-3)-\ln(x-2)$.

Q2 [t=00:40] [CLASS] $\int \frac{dx}{(x-3)(x-2)}$ (same as Q1 in factored form)
Answer: $\ln\left(\frac{x-3}{x-2}\right)+C$

Q3 [t=00:40] [CLASS] $\int \frac{dx}{(x^2+4)(x^2+9)}$
Answer: $\frac15\left(\frac12\tan^{-1}\frac x2 - \frac13\tan^{-1}\frac x3\right)+C$
Worked: $\frac15\int(\frac{1}{x^2+4}-\frac{1}{x^2+9})dx$.

Q4 [t=00:40] [CLASS] $\int \frac{dx}{x(x+1)}$
Answer: $\ln\left(\frac{x}{x+1}\right)+C$
Worked: $\int(\frac1x-\frac1{x+1})dx$.

Q5 [t=00:40] [CLASS] $\int \frac{dx}{x(x+2)}$
Answer: $\frac12\ln\left(\frac{x}{x+2}\right)+C$

Q6 [t=00:40] [CLASS] $\int \frac{dx}{(x+1)(x+4)}$
Answer: $\frac13\ln\left(\frac{x+1}{x+4}\right)+C$
Worked: $\frac13\int(\frac1{x+1}-\frac1{x+4})dx$.

Q7 [t=00:40] [CLASS] $\int \frac{dx}{x(x+3)}$
Answer: $\frac13\ln\left(\frac{x}{x+3}\right)+C$

Q8 [t=08:40] [CLASS] $\int \frac{x+3}{x+4}dx$
Answer: $x-\ln(x+4)+C$
Worked: $\int(1-\frac{1}{x+4})dx$.

Q9 [t=08:40] [CLASS] $\int \left[\frac{1}{\ln x}-\frac{1}{(\ln x)^2}\right]dx$
Answer: $\frac{x}{\ln x}+C$
Worked: $\ln x=y$, $dx=e^y dy$: $\int e^y(\frac1y-\frac1{y^2})dy = \frac{e^y}{y} = x\cdot\frac{1}{\ln x}$.

Q10 [t=08:40] [CLASS] $\int \cos^{-1}\left(\frac{1-\tan^2 x}{1+\tan^2 x}\right)dx$
Answer: $x^2+C$
Worked: integrand $=2\tan^{-1}(\tan x)=2x$ (valid on the principal branch, $0\le x<\pi/2$); $\int 2x\,dx = x^2$.

Q11 [t=08:40] [CLASS] $\int e^{x\ln a}\,e^x dx$
Answer: $\frac{(ae)^x}{\ln(ae)}+C$ (= $\frac{(ae)^x}{1+\ln a}+C$)
Worked: $e^{x\ln a}=a^x$, $a^x e^x=(ae)^x$.

Q12 [t=08:40] [CLASS] $\int \sin^{-1}(\cos x)\,dx$
Answer (mine): $\frac{\pi x}{2}-\frac{x^2}{2}+C$ (teacher reached $\int(\frac{\pi}{2}-x)dx$ at 12:40; final line erased before it was visible)
Worked: $\sin^{-1}(\cos x) = \frac\pi2 - x$ for $0\le x\le\pi$.

Q13 [t=15:20] [CLASS] $\int e^{\sin x\cos x}\cos(2x)\,dx$
Answer: $e^{\sin x\cos x}+C$
Worked: $\sin x\cos x = \frac{\sin 2x}{2}$, $\frac{d}{dx}\frac{\sin 2x}{2} = \cos 2x$; form $\int e^{f}f'dx$.

Q14 [t=15:20] [CLASS] If $\int x e^{2x}dx = e^{2x}f(x)+C$, then $f(x)=?$
Answer: $f(x)=\frac x2-\frac14$
Worked: by parts $x\frac{e^{2x}}2 - \frac{e^{2x}}{4} = e^{2x}(\frac x2-\frac14)$.

Q15 [t=15:20] [CLASS] $\int \sec^2 x\cos(\tan x)\,dx$
Answer: $\sin(\tan x)+C$
Worked: $\tan x=y$, $\sec^2x\,dx=dy$.

Q16 [t=15:20] [CLASS] $\int \frac{3x^2}{x^6+1}dx$
Answer: $\tan^{-1}(x^3)+C$
Worked: $x^3=y$, $3x^2dx=dy$, $\int\frac{dy}{y^2+1}$.

Q17 [t=15:20] [CLASS] $\int a^{\sin x}\cos x\,dx$
Answer: $\frac{a^{\sin x}}{\ln a}+C$

Q18 [t=25:50] [CLASS] $\int_0^1 x e^x dx$
Answer: $1$
Worked: $[xe^x - e^x]_0^1 = (e-e)-(0-1) = 1$.

Q19 [t=27:20] [CLASS] $\int_a^b \frac{\ln x}{x}dx$
Answer: $\frac12\ln(ab)\,\ln\left(\frac ba\right)$
Worked: $[\frac{(\ln x)^2}{2}]_a^b$, difference of squares.

Q20 [t=32:00] [CLASS] $\int_1^2 |x^2+1|\,dx$
Answer: $(\frac83+2)-(\frac13+1) = \frac{10}{3}$
Worked: $x^2+1>0$ so $|x^2+1|=x^2+1$; $[\frac{x^3}{3}+x]_1^2$.

## Class 38: Definite integrals: modulus integrands and properties (https://www.youtube.com/watch?v=pWLhyvkckdc)

**Syllabus topic**: Calculus: definite integration.

### Notes

Integrals of modulus functions
- Find the zero of the expression inside $|\cdot|$ and split the interval there: e.g. $2x-5=0\Rightarrow x=\frac52$, so $\int_0^3|2x-5|dx = \int_0^{5/2}-(2x-5)dx+\int_{5/2}^3(2x-5)dx$.
- Standard result used: $\int (ax+b)\,dx = \frac{(ax+b)^2}{2a}$ (written as $\frac{(2x-5)^2}{2\cdot2}$).

Properties of definite integrals
- $\int_0^a f(x)\,dx = \int_0^a f(a-x)\,dx$.
- $\int_{-a}^a f(x)\,dx = 0$ if $f(-x)=-f(x)$ ($f$ odd).
- $\int_{-a}^a f(x)\,dx = 2\int_0^a f(x)\,dx$ if $f(-x)=f(x)$ ($f$ even).
- Parity of products: odd $\times$ even = odd (e.g. $\sin^2x$ even, $\tan^5x$ odd; $x^3$ odd, $\sin^4x$ even).
- $f(x)=\ln\frac{1+x}{1-x}$ is odd: $f(-x)=\ln\frac{1-x}{1+x}=-\ln\frac{1+x}{1-x}=-f(x)$.
- King-property pattern: $I=\int_0^{\pi/2}\frac{\sin x}{\sin x+\cos x}dx$; with $x\to\frac\pi2-x$, $I=\int_0^{\pi/2}\frac{\cos x}{\cos x+\sin x}dx$; adding, $2I=\int_0^{\pi/2}1\,dx=\frac\pi2$, so $I=\frac\pi4$. Same for $\frac{\sqrt{\tan x}}{1+\sqrt{\tan x}}=\frac{\sqrt{\sin x}}{\sqrt{\cos x}+\sqrt{\sin x}}$: answer $\frac\pi4$.
- By parts: $\int\tan^{-1}x\,dx = x\tan^{-1}x-\frac12\ln(1+x^2)+C$ (taking $u=\tan^{-1}x$, $v=1$).
- By parts, repeated (tabular): $\int x^2e^x dx = x^2e^x-2xe^x+2e^x$.

### Questions

Q1 [t=00:00] [CLASS] $\int_0^3|2x-5|\,dx$
Answer: $\frac{13}{2}$
Worked: $-\left[\frac{(2x-5)^2}{4}\right]_0^{5/2}+\left[\frac{(2x-5)^2}{4}\right]_{5/2}^3 = \frac{25}{4}+\frac14=\frac{26}{4}=\frac{13}{2}$.

Q2 [t=00:00] [CLASS] $\int_{-1}^2|x-1|\,dx$
Answer: $\frac52$
Worked: first split written at 0, then corrected on the board to split at $x=1$: $-\left[\frac{(x-1)^2}{2}\right]_{-1}^1+\left[\frac{(x-1)^2}{2}\right]_1^2 = -(0-2)+(\frac12-0)=\frac52$.

Q3 [t=00:00] [CLASS] $\int_0^{\pi/2}\frac{\sin x}{\sin x+\cos x}dx$
Answer: $\frac\pi4$
Worked: property $\int_0^af(x)dx=\int_0^af(a-x)dx$, add the two forms, $2I=\frac\pi2$.

Q4 [t=00:00] [CLASS] $\int_0^{\pi/2}\frac{\sqrt{\tan x}}{1+\sqrt{\tan x}}dx$
Answer: $\frac\pi4$
Worked: $=\int_0^{\pi/2}\frac{\sqrt{\sin x}}{\sqrt{\cos x}+\sqrt{\sin x}}dx$, same as Q3.

Q5 [t=00:00] [CLASS] $\int_{-1}^1 x^3\,dx$
Answer: $0$ ($x^3$ odd)

Q6 [t=00:00] [CLASS] $\int_0^1\tan^{-1}(1-x)\,dx$
Answer: $\frac\pi4-\frac12\ln2$
Worked: $f(1-x)$ gives $\int_0^1\tan^{-1}x\,dx=\left[x\tan^{-1}x-\frac12\ln(1+x^2)\right]_0^1$.

Q7 [t=18:40] [CLASS] $\int_0^1x^2e^xdx$
Answer: $e-2$
Worked: $[x^2e^x-2xe^x+2e^x]_0^1=(e-2e+2e)-(0-0+2)$.

Q8 [t=18:40] [CLASS] $\int_{-1/2}^{1/2}\ln\left(\frac{1+x}{1-x}\right)dx$
Answer: $0$ (odd integrand)

Q9 [t=18:40] [CLASS] $\int_{-\pi/4}^{\pi/4}\sin^2x\tan^5x\,dx$
Answer: $0$ (even $\times$ odd = odd)

Q10 [t=18:40] [CLASS] $\int_{-2}^{2}|2x+1|\,dx$
Answer (mine): $\frac{17}{2}$ (teacher set up $\int_{-2}^{-1/2}+\int_{-1/2}^2$ at 25:20; video ends before the result)
Worked: $\int_{-2}^{-1/2}-(2x+1)dx+\int_{-1/2}^2(2x+1)dx=\frac94+\frac{25}4$. Teacher also noted $|2x+1|$ is neither even nor odd ($f(-x)=|-2x+1|$), so the symmetric shortcuts do not apply.

Q11 [t=18:40] [CLASS] $\int_{-\pi/4}^{\pi/4}x^3\sin^4x\,dx$
Answer: $0$ (odd $\times$ even = odd)

Q12 [t=26:00] [CLASS] $\int_{-2}^2|x|\,dx$
Answer: $4$
Worked: $|x|$ even, $2\int_0^2x\,dx=2\left[\frac{x^2}2\right]_0^2=4$.

## Class 39: Applications of definite integrals: area under curves (https://www.youtube.com/watch?v=qktOEYWr1tA)

**Syllabus topic**: Calculus: applications of anti-derivatives (area), definite integration.

### Notes

Area under a curve
- Area between $y=f(x)$, the $x$-axis and $x=a$, $x=b$: $A=\int_a^b f(x)\,dx$.
- Area between $x=g(y)$, the $y$-axis and $y=c$, $y=d$: $A=\int_c^d x\,dy=\int_c^d g(y)\,dy$.
- Area between two curves $y=f_1(x)$ (upper) and $y=f_2(x)$ (lower) from $x=a$ to $x=b$: $A=\int_a^b f_1(x)dx-\int_a^b f_2(x)dx=\int_a^b[f_1(x)-f_2(x)]\,dx$.
- If the curve crosses the $x$-axis inside $[a,b]$, split at the crossing and add absolute values (a plain $\int_a^b$ lets the parts cancel). E.g. $\int_{-1}^1x^3dx=0$ but the area between $y=x^3$, $x=-1$, $x=1$ is $2\int_0^1x^3dx$.
- Sketches shown ("Some graphs"): $y=x^2$, $y=|x|$, $y=x^3$, $y^2=x$, $y=\ln x$ (crosses at $x=1$), $y=e^x$.

Shortcut (boxed)
- Area enclosed between the parabolas $x^2=4ay$ and $y^2=4bx$: $A=\frac{16ab}{3}$.
- Derivation sketch on board: substitute $y=\frac{x^2}{4a}$ into $y^2=4bx$: $\frac{x^4}{16a^2}=4bx$, i.e. $x\left(\frac{x^3}{16a^2}-4b\right)=0$.

### Questions

Q1 [t=11:20] [CLASS] Area bounded by $y=2x-1$, $x=-2$, $x=2$ (and the $x$-axis).
Answer: $\frac{17}{2}$
Worked: line crosses the axis at $x=\frac12$; two triangles: $\frac12\cdot\frac32\cdot3+\frac12\cdot\frac52\cdot5=\frac94+\frac{25}4=\frac{34}4=\frac{17}2$. The teacher first showed the direct integral $\int_{-2}^2(2x-1)dx=[x^2-x]_{-2}^2$ written as "$2-2=0$" to show why direct integration fails (corrected: the signed integral is $(4-2)-(4+2)=-4$, not 0; the point stands that it is not the area).

Q2 [t=20:00] [CLASS] Area between $y=x^3$, $x=-1$, $x=1$ (and the $x$-axis).
Answer (mine): $\frac12$ (teacher wrote $\int_{-1}^1x^3dx=0$ and $A=2\int_0^1x^3dx$; the value was not shown)

Q3 [t=21:20] [CLASS] Area bounded by $y=|x|$, $y=0$, $x=2$.
Answer: $2$
Worked: triangle $\frac12\times2\times2$.

Q4 [t=21:20] [CLASS] Area bounded by $y=x^2$ and $x=y^2$.
Answer: $\frac13$
Worked: meet at $(0,0),(1,1)$; $\int_0^1(\sqrt x-x^2)dx=\left[\frac{x^{3/2}}{3/2}-\frac{x^3}3\right]_0^1=\frac23-\frac13$; also by shortcut with $4a=4b=1$: $\frac{1\times1}{3}$.

Q5 [t=21:20] [CLASS] Area bounded by $y=4x^2$ and $x=4y^2$.
Answer (mine): $\frac1{48}$ (not worked on screen)
Worked: $x^2=\frac14y$, $y^2=\frac14x$; $A=\frac{(1/4)(1/4)}{3}$.

Q6 [t=21:20] [CLASS] Area bounded by $y=3x^2$ and $x=2y^2$.
Answer (mine): $\frac1{18}$ (not worked on screen as listed; see Q7)
Worked: $x^2=\frac13y$, $y^2=\frac12x$; $A=\frac{(4a)(4b)}{3}=\frac{(1/3)(1/2)}{3}$.

Q7 [t=27:20] [CLASS] Area bounded by $y=3x^2$ and $x=4y^2$ (the version actually worked on the board).
Answer: $\frac1{36}$
Worked: $x^2=\frac13y$, $y^2=\frac14x$; $A=\frac{\frac13\times\frac14}{3}=\frac1{36}$.

Q8 [t=32:00] [CLASS] Smaller of the areas between $x^2+y^2=4$ and $x+y=2$.
Answer: $\pi-2$
Worked: quarter circle $A_1=\frac14\pi(2)^2=\pi$ minus triangle $A_2=\frac12\times2\times2=2$.


## Class 40: Applications of definite integrals: area (contd.) (https://www.youtube.com/watch?v=rNam8l5IiRY)

**Syllabus topic**: Calculus: definite integration; applications of anti-derivatives (area under curves).

### Notes

Area by strips (board "Application (contd.)")
- Area between a curve, the $x$-axis and $x=a$, $x=b$ (vertical strips): $A=\int_{x=a}^{x=b}y\,dx$.
- Area between a curve, the $y$-axis and $y=c$, $y=d$ (horizontal strips): $A=\int_{y=c}^{y=d}x\,dy$. Use this when the bounds are given as $y=$ lines (rewrite the curve as $x=g(y)$, e.g. $y=\ln x\Rightarrow x=e^y$).
- Modulus graphs: $y=|x+b|$ is a V with vertex at $x=-b$; $y=|x-a|$ is a V with vertex at $x=a$.
  $|x-1|=\begin{cases}x-1,&x\ge1\\-(x-1),&x<1\end{cases}$
- $|x|=2$ means the two lines $x=2$, $x=-2$.
- $|x|+|y|=1$ is the square (rhombus) formed by $x+y=1$, $x-y=1$, $-x+y=1$, $-x-y=1$, with vertices $(\pm1,0),(0,\pm1)$; it is 4 triangles of area $\frac12$ each.
- $y=\sqrt{4-x^2}\Rightarrow x^2+y^2=4$ ($y\ge0$): the upper half of a circle of radius 2.
- Used along the way: $\int\ln x\,dx=x\ln x-\int\frac1x\cdot x\,dx=x\ln x-x+C=x(\ln x-1)+C$ (by parts, $u=\ln x$, $v=1$).
- Curve crossing the axis: split at the roots and take absolute values of the negative parts, e.g. $A=\int_1^2y\,dx+\left|\int_2^3y\,dx\right|$.

### Questions

Q1 [t=10:50] [CLASS] Area bounded by $y=|x|$, $y=0$, $|x|=2$.
Answer: $4$
Worked: $|x|=2$ gives $x=\pm2$; by symmetry $A=2\int_0^2y\,dx=2\int_0^2x\,dx=2\left[\frac{x^2}{2}\right]_0^2=4$.

Q2 [t=14:05] [CLASS] Area bounded by $y=\ln x$, $y=0$, $x=1$, $x=e$.
Answer: $1$
Worked: $A=\int_1^e\ln x\,dx=[x(\ln x-1)]_1^e=0-(-1)=1$.

Q3 [t=22:10] [CLASS] Area bounded by $y=|x-1|$ and $y=1$.
Answer: $1$
Worked: V with vertex $(1,0)$ meets $y=1$ at $x=0$ and $x=2$; triangle $\frac12\times\text{base}\times\text{height}=\frac12\times2\times1=1$.

Q4 [t=10:50] [CLASS] Area bounded by $|x|=2$ and $|y|=3$.
Answer: $24$
Worked: rectangle $x=\pm2$, $y=\pm3$: $6\times4=24$.

Q5 [t=18:05] [CLASS] Area bounded by $y=\ln x$, $x=0$, $y=1$, $y=2$.
Answer: $e^2-e$
Worked: $x=e^y$; $A=\int_1^2x\,dy=\int_1^2e^y\,dy=[e^y]_1^2=e^2-e$.

Q6 [t=27:10] [CLASS] Area enclosed by $|x|+|y|=1$.
Answer (mine): $2$ (board shows the four triangles each labelled $\frac12$; total not written)
Worked: $4\times\frac12\times1\times1=2$.

Q7 [t=28:35] [CLASS] Area bounded by $y=\sqrt{4-x^2}$, $x=0$, $x=2$, $y=0$.
Answer (mine): $\pi$ (board shows $A=\int_0^2\sqrt{4-x^2}\,dx$ and the shaded quarter circle; value not written)
Worked: quarter of circle $x^2+y^2=4$: $\frac14\pi(2)^2=\pi$.

Q8 [t=31:35] [CLASS] Area bounded by $y=(x-1)(x-2)(x-3)$, $y=0$, $x=1$, $x=3$.
Answer (mine): $\frac12$ (video ends at the set-up $A=\int_1^2y\,dx+\left|\int_2^3y\,dx\right|$)
Worked: each part is $\frac14$ in magnitude (curve positive on $(1,2)$, negative on $(2,3)$); $\frac14+\frac14=\frac12$.

## Class 41: Ordinary differential equations: order, degree, variable separable (https://www.youtube.com/watch?v=WDcE4cIkICo)

**Syllabus topic**: Calculus: ordinary differential equations (as "application of integrals").

### Notes

Definitions
- Differential equation: an equation containing derivatives or differentials, e.g. $\frac{dy}{dx}+x+1=\sin x$, $\left(\frac{dy}{dx}\right)^2+2\frac{dy}{dx}+y=\sin x$.
- Solution of a differential equation: any relation between $y$ and $x$ (e.g. $y=f(x)$) that satisfies the given equation.
- Order: the order of the highest-order derivative in the equation.
- Degree: the power of the highest-order derivative after the equation is made free from radicals (root signs) (and fractions of derivatives).
- Examples on board:
  1. $\left(\frac{dy}{dx}\right)^1+y+1=\sin x$: order 1, degree 1.
  2. $\left(\frac{d^2y}{dx^2}\right)^2+2\frac{dy}{dx}+3y=\cos x$: order 2, degree 2 (teacher first wrote "1, 2", then corrected to "2, 2").
  3. $\left(\frac{d^2y}{dx^2}\right)^1+2\left(\frac{dy}{dx}\right)^3+y=x$: order 2, degree 1 (the cube is on the lower derivative).
  4. $\sqrt{\frac{dy}{dx}+1}=\left(\frac{d^2y}{dx^2}\right)^1$: square first, $\frac{dy}{dx}+1=\left(\frac{d^2y}{dx^2}\right)^2$: order 2, degree 2.
- Checking a given solution: differentiate $y$ and substitute into each option.

Methods of solving: (1) variable separable form
- $\frac{dy}{dx}=f(x,y)$; separate the variables to $g(y)\,dy=h(x)\,dx$; integrate both sides $\int g(y)\,dy=\int h(x)\,dx$, giving $G(y)=H(x)+C$.
- Only one arbitrary constant is needed: $\frac{y^3}{3}+c_1=\frac{x^3}{3}+c_2$ merges to $\frac{y^3}{3}=\frac{x^3}{3}+c$. The constant may be written in any convenient form ($\tan^{-1}c$, $\sin^{-1}c$, $\ln c$) to tidy the answer.
- Results used: $\int\frac{f'(x)}{f(x)}dx=\ln f(x)+C$; $\int\frac{dx}{1+x^2}=\tan^{-1}x$; $\int\frac{dx}{\sqrt{1-x^2}}=\sin^{-1}x$;
  $\sin^{-1}a-\sin^{-1}b=\sin^{-1}\left(a\sqrt{1-b^2}-b\sqrt{1-a^2}\right)$.

### Questions

Q1 [t=12:35] [CLASS] Order and degree of $\left(\frac{d^3y}{dx^3}\right)^2+\left(\frac{d^2y}{dx^2}\right)^4+4y=0$.
Answer: order 3, degree 2.

Q2 [t=12:35] [CLASS] Order and degree of $\frac{d^3y}{dx^3}=\sqrt{5+\left(\frac{dy}{dx}\right)^4}$.
Answer: order 3, degree 2
Worked: square to remove the root: $\left(\frac{d^3y}{dx^3}\right)^2=5+\left(\frac{dy}{dx}\right)^4$.

Q3 [t=11:15] [CLASS] Order and degree of $\sqrt{\frac{dy}{dx}+1}=\frac{d^2y}{dx^2}$.
Answer: order 2, degree 2 (after squaring: $\frac{dy}{dx}+1=\left(\frac{d^2y}{dx^2}\right)^2$).

Q4 [t=15:00] [CLASS] $y=\cos x$ is a solution of [function partly illegible, read as $\cos x$; the answer is the same for $\sin x$]
a) $\frac{dy}{dx}-y=0$ b) $\frac{dy}{dx}+y=0$ c) $\frac{d^2y}{dx^2}+y=0$ d) $\frac{d^2y}{dx^2}-y=0$
Answer: c)
Worked: $y''=-\cos x=-y$.

Q5 [t=16:00] [CLASS] $y=e^{2x}$ is a solution of
a) $\frac{d^2y}{dx^2}+4y=0$ b) $\frac{d^2y}{dx^2}-4y=0$ c) $\frac{dy}{dx}-4y=0$ d) $4\frac{dy}{dx}-y=0$
Answer: b)
Worked: $y'=2e^{2x}$, $y''=4e^{2x}$; $4e^{2x}-4e^{2x}=0$; c) gives $2e^{2x}-4e^{2x}\ne0$.

Q6 [t=21:20] [CLASS] Solution of $\frac{dy}{dx}=x^2$.
Answer: $y=\frac{x^3}{3}+c$
Worked: $\int dy=\int x^2dx$.

Q7 [t=21:20] [CLASS] Solution of $\frac{dy}{dx}=\frac{x^2}{y^2}$.
Answer: $y^3=x^3+c$
Worked: $\int y^2dy=\int x^2dx$: $\frac{y^3}{3}=\frac{x^3}{3}+c$, constant absorbed.

Q8 [t=25:20] [CLASS] Solution of $\frac{dy}{dx}=\frac{y^2}{x^2}$.
Answer: $y-x=cxy$
Worked: $\int\frac{1}{y^2}dy=\int\frac1{x^2}dx$: $-\frac1y=-\frac1x+c$, so $\frac1x-\frac1y=c$, i.e. $y-x=cxy$ (also written $x-y=cxy$; same family with $c\to-c$).

Q9 [t=27:15] [CLASS] Solve $\frac{dy}{dx}+2x=3e^{-3x}$.
Answer: $y+e^{-3x}+x^2=c$
Worked: $\int dy=\int(3e^{-3x}-2x)dx$: $y=\frac{3e^{-3x}}{-3}-\frac{2x^2}{2}+c$.

Q10 [t=32:10] [CLASS] Solve $(1+y^2)dx+(1+x^2)dy=0$.
Answer: $\tan^{-1}y+\tan^{-1}x=\tan^{-1}c$ (i.e. $x+y=c(1-xy)$)
Worked: $\int\frac{dy}{1+y^2}=-\int\frac{dx}{1+x^2}$: $\tan^{-1}y=-\tan^{-1}x+\tan^{-1}c$.

Q11 [t=32:10] [CLASS] Solve $(x+\sqrt x)dy=dx$.
Answer: $y=2\ln(\sqrt x+1)+c$
Worked: $\int dy=\int\frac{dx}{\sqrt x(\sqrt x+1)}=2\int\frac{\frac1{2\sqrt x}}{\sqrt x+1}dx$, of the form $\int\frac{f'}{f}=\ln f$.

Q12 [t=34:45] [CLASS] Solve $\sqrt{1-y^2}\,dx-\sqrt{1-x^2}\,dy=0$.
Answer: $y\sqrt{1-x^2}-x\sqrt{1-y^2}=c$
Worked: $\int\frac{dy}{\sqrt{1-y^2}}=\int\frac{dx}{\sqrt{1-x^2}}$: $\sin^{-1}y=\sin^{-1}x+\sin^{-1}c$; $\sin^{-1}y-\sin^{-1}x=\sin^{-1}\left(y\sqrt{1-x^2}-x\sqrt{1-y^2}\right)=\sin^{-1}c$.
