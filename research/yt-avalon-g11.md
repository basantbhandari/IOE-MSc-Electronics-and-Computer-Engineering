# Avalon Space, IOE MSc Entrance Preparation: group g11 (question-set videos)

- Group: g11 (non-class videos: old questions, practice sets, EC question set, entrance discussion)
- Topics: 2079 recalled maths questions and older IOE MSc (2076) maths questions; maths practice
  sets 1-2; Electronics & Computer Engineering question set 1; IOE MSc entrance discussion 2079/80
- Videos:
  - 2079 Msc Entrance Mathematics Old Questions: https://www.youtube.com/watch?v=Kw36dmNOg68
  - Mathematics Practise Question Set - 2: https://www.youtube.com/watch?v=nIsq-AU4sgs
  - Mathematics Practise Question Set - 1: https://www.youtube.com/watch?v=xrp2cZ6B7SM
  - Electronics & Computer Engineering Question Set - 1: https://www.youtube.com/watch?v=wlFXlByiZro
  - IOE MSc Entrance Discussion 2079/80: https://www.youtube.com/watch?v=UY6BNhC6Zcc
- Method: frames every 2 s, scroll-offset tracking to pick non-overlapping screens; all text read
  from screen. These videos are typed documents that scroll (no teacher board work), so there are
  few notes; the questions are the content. Answers marked "mine" were checked with sympy
  (scratch script `g11_chk*.py`).

## Video: 2079 Msc Entrance Mathematics Old Questions (https://www.youtube.com/watch?v=Kw36dmNOg68)

A typed document scrolled on screen (no narration on screen, no worked solutions). Two lists:
"2079 MSc Entrance Mathematics Questions" (16 topic-only recalls of the 2079 paper) and
"Old MSc Entrance Questions" (38 items; items 30-38 carry the label `[IOE MSc 2076]`, items 1-29
have no year; several of 1-9 are retyped versions of 30-38).

**Notes**: none taught; the only "answer" text on screen is Q18 (Cayley-Hamilton, underlined), Q25
(`answer=2*pie*7*0.95`) and Q14 (`?? 1/2R`).

**Syllabus topic**: Mathematics B, all units (sets/functions, coordinate geometry, algebra incl.
matrices/determinants/series/P&C, vector calculus, calculus/ODE, probability/statistics,
trigonometry/logarithm, Laplace transform).

### List 1: "2079 MSc Entrance Mathematics Questions" (topic-only recalls)

Q1 [t=00:16] [OLD IOE MSc 2079 (screen: "2079 MSc Entrance Mathematics Questions")] "|2x-3|=x sum of two number is"
Likely form (my reconstruction): The sum of the roots of $|2x-3| = x$ is a) 3 b) 4 c) 1 d) 2
Answer (mine): b) 4
Worked: $2x-3=x \Rightarrow x=3$; $-(2x-3)=x \Rightarrow x=1$; both satisfy $x\ge 0$; sum $=4$.

Q2 [t=00:16] [OLD IOE MSc 2079 (same heading)] "Permutation of word apple"
Likely form (my reconstruction): The number of arrangements of the letters of APPLE is a) 120 b) 60 c) 24 d) 30
Answer (mine): b) 60
Worked: 5 letters, P repeated twice: $5!/2! = 60$.

Q3 [t=00:16] [OLD IOE MSc 2079 (same heading)] "Unit set function"
Likely form (my reconstruction, wording too vague to be sure): A set containing exactly one element is called a) null set b) unit (singleton) set c) power set d) universal set
Answer (mine): b) [recall ambiguous; it may instead refer to the unit step function]

Q4 [t=00:16] [OLD IOE MSc 2079 (same heading)] "Integration of 1/ root x-1 + root x"
Likely form (my reconstruction): $\int \frac{dx}{\sqrt{x-1}+\sqrt{x}} =$ a) $\frac23\left[x^{3/2}-(x-1)^{3/2}\right]+C$ b) $\frac23\left[x^{3/2}+(x-1)^{3/2}\right]+C$ c) $2(\sqrt x-\sqrt{x-1})+C$ d) none
Answer (mine): a)
Worked: rationalise: $\frac{1}{\sqrt{x}+\sqrt{x-1}} = \sqrt{x}-\sqrt{x-1}$ (denominator $x-(x-1)=1$); integrate term by term.

Q5 [t=00:16] [OLD IOE MSc 2079 (same heading)] "Cos square x+y+z=1"
Likely form (my reconstruction): If a line makes angles $\alpha,\beta,\gamma$ with the axes, $\cos^2\alpha+\cos^2\beta+\cos^2\gamma =$ a) 0 b) 1 c) 2 d) 3
Answer (mine): b) 1 (direction cosines: $l^2+m^2+n^2=1$; equivalently $\sin^2\alpha+\sin^2\beta+\sin^2\gamma=2$)

Q6 [t=00:16] [OLD IOE MSc 2079 (same heading)] "Particular integral of d4-6d2+10 for sin2x"
Likely form (my reconstruction): The P.I. of $(D^4-6D^2+10)y=\sin 2x$ is a) $\frac{\sin 2x}{50}$ b) $\frac{\sin 2x}{10}$ c) $-\frac{\sin 2x}{30}$ d) $\frac{\cos 2x}{50}$
Answer (mine): a) $\frac{\sin 2x}{50}$
Worked: put $D^2=-4$: $16+24+10=50$.

Q7 [t=00:16] [OLD IOE MSc 2079 (same heading)] "Probability of getting more than 4 in roll of dice"
Likely form (my reconstruction): A die is rolled once; P(number > 4) = a) 1/6 b) 1/3 c) 1/2 d) 2/3
Answer (mine): b) 1/3 (outcomes 5, 6)

Q8 [t=00:16] [OLD IOE MSc 2079 (same heading)] "Singular matrix value of k"
Likely form (my reconstruction, modelled on List 2 Q10): $\begin{pmatrix}1&2&3\\4&5&6\\k&2&1\end{pmatrix}$ is singular for $k=$ a) 1 b) 2 c) 3 d) 4
Answer (mine): c) 3 (see List 2 Q10)

Q9 [t=00:16] [OLD IOE MSc 2079 (same heading)] "Line integral fdr =xi+yj+zk for line integral (0,0,0 to 1,1,1)"
Likely form (my reconstruction): If $\vec F = x\hat i+y\hat j+z\hat k$, $\int_C \vec F\cdot d\vec r$ from $(0,0,0)$ to $(1,1,1)$ is a) 1 b) 3/2 c) 3 d) 0
Answer (mine): b) 3/2
Worked: $\vec F=\nabla\phi$, $\phi=\frac12(x^2+y^2+z^2)$, path independent: $\phi(1,1,1)-\phi(0,0,0)=3/2$.

Q10 [t=00:36] [OLD IOE MSc 2079 (same heading)] "Sinx=1/2 trigonometry topic"
Likely form (my reconstruction): The general solution of $\sin x = \frac12$ is a) $n\pi+(-1)^n\frac{\pi}{6}$ b) $2n\pi\pm\frac{\pi}{6}$ c) $n\pi\pm\frac{\pi}{6}$ d) $n\pi+\frac{\pi}{3}$
Answer (mine): a)

Q11 [t=00:36] [OLD IOE MSc 2079 (same heading)] "Divergence of a function"
Likely form (my reconstruction): $\nabla\cdot(x\hat i+y\hat j+z\hat k) =$ a) 0 b) 1 c) 3 d) $x+y+z$
Answer (mine): c) 3

Q12 [t=00:36] [OLD IOE MSc 2079 (same heading)] "Integrate asinx+bcosx/sinx+cosx from 0 to pie/2"
Likely form (my reconstruction): $\int_0^{\pi/2}\frac{a\sin x+b\cos x}{\sin x+\cos x}dx =$ a) $\frac{(a+b)\pi}{2}$ b) $\frac{(a+b)\pi}{4}$ c) $(a+b)\pi$ d) $\frac{(a-b)\pi}{4}$
Answer (mine): b) $\frac{(a+b)\pi}{4}$
Worked: with $x\to\frac{\pi}{2}-x$, $I=\int\frac{a\cos x+b\sin x}{\sin x+\cos x}$; adding, $2I=(a+b)\frac{\pi}{2}$. (sympy check with $a=2,b=5$: $7\pi/4$.)

Q13 [t=00:36] [OLD IOE MSc 2079 (same heading)] "Sinb =? In terms of root s(s-a) (s-b) (s-c)"
Likely form (my reconstruction): In $\triangle ABC$, $\sin B =$ a) $\frac{2}{ac}\sqrt{s(s-a)(s-b)(s-c)}$ b) $\frac{1}{ac}\sqrt{\cdot}$ c) $\frac{2}{ab}\sqrt{\cdot}$ d) $\frac{2}{bc}\sqrt{\cdot}$
Answer (mine): a)
Worked: $\Delta=\frac12 ac\sin B$ and $\Delta=\sqrt{s(s-a)(s-b)(s-c)}$ (Heron).

Q14 [t=00:36] [OLD IOE MSc 2079 (same heading)] "sinA/a=sinB/b=sinC/c = ?? 1/2R"
Likely form (my reconstruction): $\frac{\sin A}{a}=\frac{\sin B}{b}=\frac{\sin C}{c}=$ a) $2R$ b) $\frac{1}{2R}$ c) $R$ d) $\frac{R}{2}$
Answer (screen hint "1/2R"; mine agrees): b) $\frac{1}{2R}$ (sine rule $a/\sin A = 2R$)

Q15 [t=00:36] [OLD IOE MSc 2079 (same heading)] "Find max value of a function f(x)"
Likely form (my reconstruction): The maximum value of $f(x)=3\sin x+4\cos x$ is a) 3 b) 4 c) 5 d) 7
Answer (mine): c) 5 ($\sqrt{a^2+b^2}$). [function not recalled on screen]

Q16 [t=00:42] [OLD IOE MSc 2079 (same heading)] "Point of discontinuity"
Likely form (my reconstruction): $f(x)=\frac{x^2-1}{x^2-5x+6}$ is discontinuous at a) $x=1$ b) $x=2,3$ c) $x=-1$ d) nowhere
Answer (mine): b) (zeros of the denominator). [function not recalled on screen]

### List 2: "Old MSc Entrance Questions"

Type for Q17-Q45: the screen heading "Old MSc Entrance Questions" labels them as old questions but
shows no year, so type = `OLD IOE MSc (year not shown)`. Q46-Q54 carry the explicit label
`[IOE MSc 2076]`. Original list numbers are given in brackets.

Q17 [t=00:46] [OLD IOE MSc (year not shown; heading "Old MSc Entrance Questions")] (list #1) If $U=\{0,1,2,\dots,9\}$, $A=\{0,1,2,3,4\}$, $B=\{5,6,7\}$, $D=\{7,8,9\}$, find $(B\cup D)'$.
a) U b) A c) B d) D
Answer (mine): b) A
Worked: $B\cup D=\{5,6,7,8,9\}$, complement $=\{0,1,2,3,4\}=A$.

Q18 [t=00:46] [OLD IOE MSc (year not shown)] (list #2) "In Caley Hamilton theorem **every matrix satisfies its characteristics equation**" (no options; underlined text is the answer shown).
Answer (screen): every matrix satisfies its characteristic equation (same as Q51).

Q19 [t=00:46] [OLD IOE MSc (year not shown)] (list #3) $\tan y\,dx+\tan x\,dy=0$, solution of differential equation:
a) $\sin x\sin y=c$ b) $\cos x\cos y=c$ c) $\tan x\tan y=c$ d) None
Answer (mine): a) $\sin x\sin y=c$
Worked: divide by $\tan x\tan y$: $\cot x\,dx+\cot y\,dy=0 \Rightarrow \ln\sin x+\ln\sin y=\ln c$. (Note: Q48 [2076] has $\tan x\,dx+\tan y\,dy=0$, answer b; this retyped version swaps $x,y$, which changes the answer.)

Q20 [t=00:46] [OLD IOE MSc (year not shown)] (list #4) $\begin{vmatrix}1&\omega&\omega^2\\ \omega&\omega^2&1\\ \omega^2&\omega&1\end{vmatrix}=?$ (no options; see Q49)
Answer (mine): 0
Worked: sympy: $\det=-\omega(\omega-1)^2(\omega+1)(\omega^2+\omega+1)=0$ since $1+\omega+\omega^2=0$.

Q21 [t=00:46] [OLD IOE MSc (year not shown)] (list #5) Laplace transform of $t^2$:
a) $\frac{2!}{s^3}$ b) $\frac{3!}{s^4}$ c) $\frac{4!}{s^5}$ d) None
Answer (mine): a) ($\mathcal L\{t^n\}=n!/s^{n+1}$)

Q22 [t=00:56] [OLD IOE MSc (year not shown)] (list #6) If a, b, c are in G.P and $a^x=b^y=c^z$ then x, y, z are in (screen: "then z, y, z are in")
a) H.P b) A.P c) G.P d) None
Answer (mine): a) H.P
Worked: $a^x=b^y=c^z=k \Rightarrow \log a=\frac{\log k}{x}$ etc.; $b^2=ac \Rightarrow \frac2y=\frac1x+\frac1z$.

Q23 [t=00:56] [OLD IOE MSc (year not shown)] (list #7) $\frac{1}{r_1}+\frac{1}{r_2}+\frac{1}{r_3}=?$
a) $\frac{R^2}{r}$ b) $\frac{1}{r}$ c) $\frac{R}{r}$ d) $\frac{r}{R}$
Answer (mine): b) $\frac1r$
Worked: $r_1=\frac{\Delta}{s-a}$ etc.: $\sum\frac{1}{r_i}=\frac{3s-(a+b+c)}{\Delta}=\frac{s}{\Delta}=\frac1r$.

Q24 [t=01:12] [OLD IOE MSc (year not shown)] (list #8) If $x<y<-1$ which is positive?
a) $-x^2$ b) $x^2y$ c) $-xy$ d) $\frac{x^2}{y^2}$
Answer (mine): d)
Worked: $x,y<0$: $-x^2<0$, $x^2y<0$, $xy>0 \Rightarrow -xy<0$, $x^2/y^2>0$.

Q25 [t=01:12] [OLD IOE MSc (year not shown)] (list #9) If the radius of circular plate is increasing at the rate of 0.35 cm/s. Determine the rate of change of area at r = 7 cm. Screen: "answer=2*pie*7*0.95".
Answer (mine): $\frac{dA}{dt}=2\pi r\frac{dr}{dt}=2\pi(7)(0.35)=4.9\pi\approx 15.39\ \text{cm}^2/\text{s}$.
Disagreement: the screen key uses 0.95 instead of the given 0.35 ($2\pi\cdot7\cdot0.95\approx41.78$). The formula is right; the number is a typo (corrected: 0.35). Mine is right.

Q26 [t=01:16] [OLD IOE MSc (year not shown)] (list #10) $\begin{vmatrix}1&2&3\\4&5&6\\a&2&1\end{vmatrix}$ is singular for a = ?
Answer (mine): $a=3$
Worked: $\det = 1(5-12)-2(4-6a)+3(8-5a) = -7-8+12a+24-15a = 9-3a = 0$.

Q27 [t=01:20] [OLD IOE MSc (year not shown)] (list #11) If p and q are roots of $ax^2+bx+c=0$ then find $\frac1p+\frac1q$.
Answer (mine): $-\frac{b}{c}$ ($=\frac{p+q}{pq}=\frac{-b/a}{c/a}$)

Q28 [t=01:20] [OLD IOE MSc (year not shown)] (list #12) Three of ten balls are defective. If four balls are drawn, determine the probability of getting only one defective balls.
Answer (mine): $\frac{\binom31\binom73}{\binom{10}{4}}=\frac{3\cdot35}{210}=\frac12$

Q29 [t=01:20] [OLD IOE MSc (year not shown)] (list #13) If mean is 4 & S.D is 25. Determine coefficient of variation.
Answer (mine): $CV=\frac{\sigma}{\bar x}\times100\%=\frac{25}{4}\times100=625\%$ (numbers as shown; unusual but valid).

Q30 [t=01:20] [OLD IOE MSc (year not shown)] (list #14) $\lim_{x\to0}\frac{\sin x+\log(1-x)}{x^2}$
Answer (mine): $-\frac12$
Worked: $\sin x=x-\frac{x^3}{6}+\dots$, $\log(1-x)=-x-\frac{x^2}{2}-\dots$; numerator $\approx-\frac{x^2}{2}$.

Q31 [t=01:20] [OLD IOE MSc (year not shown)] (list #15) For what value of "p" the equation represents circle $\frac{p(x+1)^2}{3}+\frac{(y+1)^2}{4}=1$
Answer (mine): $p=\frac34$ (coefficients of $x^2$ and $y^2$ equal: $p/3=1/4$)

Q32 [t=01:20] [OLD IOE MSc (year not shown)] (list #16) Inverse Laplace of $\frac{s}{s^2+a^2}$
a) $\cos at$ b) $\sin at$ c) $(\sin)^2 at$ d) $(\cos)^2 at$
Answer (mine): a) $\cos at$

Q33 [t=01:26] [OLD IOE MSc (year not shown)] (list #17) If $\operatorname{cosec}^2x=\cot x$
a) $x=n\pi\pm\frac{\pi}{4}$ b) $x=n\pi\pm\frac{\pi}{2}$ c) $n\pi+\frac{\pi}{4}$ (no d shown)
Answer (mine): no real solution as printed: $1+\cot^2x=\cot x \Rightarrow \cot^2x-\cot x+1=0$, discriminant $-3<0$. If the intended equation is $\operatorname{cosec}^2x=2\cot x$ then $\cot x=1$, $x=n\pi+\frac{\pi}{4}$ (c). [The stem is probably mistyped; I cannot confirm the intended version.]

Q34 [t=01:26] [OLD IOE MSc (year not shown)] (list #18) $\lim_{x\to\infty}\frac{1-n^2}{n}$ (screen mixes x and n)
Answer (mine): reading it as $n\to\infty$: $\frac1n-n\to-\infty$ (limit does not exist / diverges).

Q35 [t=01:26] [OLD IOE MSc (year not shown)] (list #19) $\frac{d}{dn}\left(\frac{\log x}{10}\right)$ (screen mixes n and x)
Answer (mine): reading it as $\frac{d}{dx}$: $\frac{1}{10x}$ (natural log). If it means $\log_{10}x=\frac{\ln x}{\ln 10}$ then $\frac{1}{x\ln10}$.

Q36 [t=01:42] [OLD IOE MSc (year not shown)] (list #20) $\log_{16}(4)$
Answer (mine): $\frac12$ ($16^{1/2}=4$)

Q37 [t=01:42] [OLD IOE MSc (year not shown)] (list #21) "Stoke's Theorem" (topic only)
Likely form (my reconstruction): Stokes' theorem states $\oint_C\vec F\cdot d\vec r=$ a) $\iint_S(\nabla\times\vec F)\cdot\hat n\,dS$ b) $\iiint_V\nabla\cdot\vec F\,dV$ c) $\iint_S\vec F\cdot\hat n\,dS$ d) 0
Answer (mine): a)

Q38 [t=01:42] [OLD IOE MSc (year not shown)] (list #22) Solve $\tan x\frac{dy}{dx}+y=\sin x$
Answer (mine): $y\sin x=\frac{\sin^2x}{2}+C$, i.e. $y=\frac{\sin x}{2}+C\operatorname{cosec}x$
Worked: $y'+y\cot x=\cos x$; I.F. $=e^{\int\cot x}=\sin x$; $y\sin x=\int\sin x\cos x\,dx$. (sympy dsolve agrees up to the constant.)

Q39 [t=01:42] [OLD IOE MSc (year not shown)] (list #23) $u=\tan^{-1}\left(\frac{x^3+y^3}{x+y}\right)$, find $x\frac{\partial u}{\partial x}+y\frac{\partial u}{\partial y}$
Answer (mine): $\sin 2u$
Worked: $\tan u$ is homogeneous of degree 2; Euler: $x u_x+y u_y=n\frac{f(u)}{f'(u)}=2\frac{\tan u}{\sec^2u}=\sin2u$ (sympy verified).

Q40 [t=01:42] [OLD IOE MSc (year not shown)] (list #24) "Area of p given by adjacent sides of vector" (topic only)
Likely form (my reconstruction): The area of the parallelogram with adjacent sides $\vec a$, $\vec b$ is a) $\vec a\cdot\vec b$ b) $|\vec a\times\vec b|$ c) $\frac12|\vec a\times\vec b|$ d) $|\vec a||\vec b|$
Answer (mine): b) (triangle: $\frac12|\vec a\times\vec b|$)

Q41 [t=01:46] [OLD IOE MSc (year not shown)] (list #25) "Find the curl of the vector" (topic only)
Likely form (my reconstruction): $\nabla\times(x\hat i+y\hat j+z\hat k)=$ a) $\vec 0$ b) 3 c) $\hat i+\hat j+\hat k$ d) $x+y+z$
Answer (mine): a) $\vec 0$

Q42 [t=01:46] [OLD IOE MSc (year not shown)] (list #26) "Particular integral of 2nd order derivative y''-3y'+6y=0"
Answer (mine): the equation is homogeneous, so P.I. $=0$; C.F.: $m^2-3m+6=0$, $m=\frac32\pm\frac{\sqrt{15}}{2}i$, $y=e^{3x/2}\left(c_1\cos\frac{\sqrt{15}}{2}x+c_2\sin\frac{\sqrt{15}}{2}x\right)$. [the right-hand side of the original question was probably not recalled]

Q43 [t=01:46] [OLD IOE MSc (year not shown)] (list #27) Probability of getting at least one head in 5 consecutive tosses
Answer (mine): $1-(1/2)^5=\frac{31}{32}$

Q44 [t=01:46] [OLD IOE MSc (year not shown)] (list #28) A fair die is rolled. What is the probability of getting odd number?
Answer (mine): $\frac12$

Q45 [t=01:46] [OLD IOE MSc (year not shown)] (list #29) The area bounded by line y=sinx & y=cosx (no interval given)
Answer (mine): between consecutive intersections $x=\frac{\pi}{4}$ and $\frac{5\pi}{4}$: $\int(\sin x-\cos x)dx=2\sqrt2$ (sympy). [interval not stated on screen; with $0\le x\le\frac{\pi}{4}$ and the y-axis it would be $\sqrt2-1$]

Q46 [t=01:50] [OLD IOE MSc 2076 (screen: "[IOE MSc 2076]")] (list #30) If $U=\{0,1,2,3,\dots,9\}$, $A=\{0,1,2,3,4\}$, $B=\{5,6,7\}$, $C=\{7,8,9\}$. Find $(B\cup C)'$
a) U b) A c) B d) C
Answer (mine): b) A

Q47 [t=01:50] [OLD IOE MSc 2076] (list #31) What is the laplace transform of $f(t)=t^2$?
a) $\frac{\Gamma(2)}{s^3}$ b) $\frac{s^3}{2}$ c) $\frac{2}{s^3}$ d) $\frac{1}{s^3}$ [options rendered overlapping on screen; read as shown]
Answer (mine): c) $\frac{2}{s^3}$ ($=\Gamma(3)/s^3$)

Q48 [t=02:06] [OLD IOE MSc 2076] (list #32) The solution of differential equation $\tan x\,dx+\tan y\,dy=0$ is
a) $\sin x\sin y=c$ b) $\cos x\cos y=c$ c) $\tan x\tan y=c$ d) None
Answer (mine): b) $\cos x\cos y=c$
Worked: $-\ln\cos x-\ln\cos y=$ const (sympy verified).

Q49 [t=02:06] [OLD IOE MSc 2076] (list #33) What is the value of $\begin{vmatrix}1&\omega&\omega^2\\ \omega&\omega^2&1\\ \omega^2&\omega&1\end{vmatrix}$
a) $\omega$ b) $\omega^2$ c) $\omega^3$ d) 0
Answer (mine): d) 0 (see Q20)

Q50 [t=02:14] [OLD IOE MSc 2076] (list #34) $\int_{-\pi/2}^{\pi/2}\cos x\,dx$
a) 2 b) 0 c) 1 d) -1
Answer (mine): a) 2

Q51 [t=02:14] [OLD IOE MSc 2076] (list #35) "Every matrix satisfies its characteristic equation". The given statement is
a) Inverse eigenvalues theorem b) Caylay Hamilton Theorem c) Cramer's Theorem d) Principal axis theorem
Answer (mine): b) Cayley-Hamilton theorem

Q52 [t=02:14] [OLD IOE MSc 2076] (list #36) If a,b,c are in GP and $a^x=b^y=c^z$ then x,y,z are in
a) AP b) GP c) HP d) None
Answer (mine): c) HP (see Q22)

Q53 [t=02:32] [OLD IOE MSc 2076] (list #37) $\mathcal L(e^{3t}-e^{-3t})$
a) $\frac{6}{s^2-9}$ b) $\frac{6}{s^2+9}$ c) $\frac{s}{s^2-9}$ d) $\frac{s}{s^2+9}$
Answer (mine): a) ($\frac{1}{s-3}-\frac{1}{s+3}$; sympy)

Q54 [t=02:32] [OLD IOE MSc 2076] (list #38) If $\phi=xyz$, then $\nabla\times(\nabla\phi)$
a) 3 b) 0 c) xyz d) x+y+z
Answer (mine): b) 0 (curl of a gradient is zero)

**Off-syllabus**: none.

## Video: Mathematics Practise Question Set - 2 (https://www.youtube.com/watch?v=nIsq-AU4sgs)

A typed model paper scrolled on screen, header "INSTITUTE OF ENGINEERING / TRIBHUVAN UNIVERSITY /
2080-01-07 / Subject: Math & English / Time: 1 hour / Full Marks: 50", sections
"Mathematics [40 x 1 = 40]" and "English [5 x 1 = 5]", followed by an "ANSWERS 2080-01-07" key
(t=08:08). The screen does not call it a past paper (the video title calls it a practice set), so
all items are typed `CLASS`. Several radicals were lost in the document's rendering (Q2, Q34, Q35,
Q36); I note where the key only makes sense with the radical restored.

**Notes**: none taught (questions and answer key only).

**Syllabus topic**: Mathematics B (sets/functions, coordinate geometry 2D/3D, algebra, matrices,
LP, vector algebra/calculus, calculus, ODE, statistics/probability, trigonometry, Fourier/Laplace,
logarithm) and Section A Communication English (critical reasoning, text completion, error
analysis, analogy).

Q1 [t=00:16] [CLASS] If $A=\{3,4,1,7\}$ and $B=\{3,4\}$, then $n\{(A\times B)\cap(B\times A)\}$ is equal to (screen prints "0" for n)
a) 2 b) 4 c) 6 d) 8
Answer: b (key); mine agrees.
Worked: $(A\times B)\cap(B\times A)=(A\cap B)\times(A\cap B)=\{3,4\}^2$, 4 pairs.

Q2 [t=00:16] [CLASS] Domain of $f(x)=\frac{1}{x^2-3x+2}$ is
a) $(-\infty,1)$ b) $(-\infty,1)\cup(2,\infty)$ c) $(-\infty,1]\cup[2,\infty)$ d) $(-\infty,1]$
Answer: b (key).
Mine: as printed the domain is $\mathbb R\setminus\{1,2\}$, which is not an option; the key b is right for $f(x)=\frac{1}{\sqrt{x^2-3x+2}}$ (needs $(x-1)(x-2)>0$), so the radical was almost certainly lost in typesetting.

Q3 [t=00:16] [CLASS] The equation of normal at the point $(at^2,2at)$ on $y^2=4ax$
a) $tx+y=at^3+2at$ b) $y+tx=at^2$ c) $y-tx=at^3+2at$ d) $tx+y=at$
Answer: a (key); mine agrees (slope of normal $=-t$).

Q4 [t=00:16] [CLASS] If $5x^2+\lambda y^2=3$ represents rectangular hyperbola, then $\lambda=$
a) 5 b) 25 c) $-5$ d) $-3$
Answer: c (key); mine agrees ($a^2=b^2$ needs $\lambda=-5$).

Q5 [t=00:16] [CLASS] The distance between the parallel planes $3x-4y+12z-1=0$ and $6x-8y+24z+1=0$
a) 3/15 b) 3/16 c) 3/26 d) 3/24
Answer: c (key); mine agrees: write the first as $6x-8y+24z-2=0$; $d=\frac{|-2-1|}{\sqrt{36+64+576}}=\frac{3}{26}$.

Q6 [t=00:16] [CLASS] If $4x+4y-kz=0$ contains the line $\frac{x-1}{2}=\frac{y+1}{3}=\frac{z}{4}$, then $k=$
a) 1 b) 3 c) 5 d) 7
Answer: c (key); mine agrees: $(1,-1,0)$ lies on the plane; normal $\perp$ direction: $8+12-4k=0$.

Q7 [t=01:28] [CLASS] For what value of [p], the difference of the roots of equation $x^2-px+8$ is 2?
a) $\pm2$ b) $\pm4$ c) $\pm6$ d) $\pm8$
Answer: c (key); mine agrees: $(\alpha-\beta)^2=p^2-32=4$.

Q8 [t=01:28] [CLASS] If z be complex number, then $|z-(2,3)|=5$ represents
a) circle b) parabola c) ellipse d) hyperbola
Answer: a (key); mine agrees (centre $2+3i$, radius 5).

Q9 [t=01:28] [CLASS] If the sum of first 6 terms of a G.P. is 9 times the sum of its first 3 terms, then its common ratio?
a) 3 b) 4 c) 6 d) 2
Answer: d (key); mine agrees: $S_6/S_3=1+r^3=9$.

Q10 [t=01:28] [CLASS] A candidate has to pass in 5 different subjects in an examination. The number of ways in which he may fail in (is)
a) 30 b) 31 c) 32 d) 33
Answer: b (key); mine agrees: $2^5-1=31$ (fail in at least one).

Q11 [t=01:28] [CLASS] Solution of inequality $\frac{x-7}{x+3}>2$ is
a) $(-\infty,-13)$ b) $(-3,\infty)$ c) $(-13,-3)$ d) $(-13,3)$
Answer: c (key); mine agrees: $\frac{-(x+13)}{x+3}>0 \iff -13<x<-3$.

Q12 [t=01:28] [CLASS] If $A=\begin{bmatrix}\cos x&\sin x\\-\sin x&\cos x\end{bmatrix}$ and $A(\operatorname{adj}A)=\lambda\begin{bmatrix}1&0\\0&1\end{bmatrix}$, then $\lambda=$
a) 0 b) 1 c) 2 d) 3
Answer: b (key); mine agrees: $A\,\operatorname{adj}A=|A|I$, $|A|=1$.

Q13 [t=01:28] [CLASS] If $A=[a_{ij}]_{3\times3}$ and $A_{ij}$ be co-factor of $a_{ij}$ then $|A|=$
a) $a_{11}A_{21}+a_{12}A_{22}+a_{13}A_{23}$ b) $a_{11}A_{31}+a_{12}A_{32}+a_{13}A_{33}$ c) $a_{11}A_{11}+a_{12}A_{21}+a_{13}A_{31}$ d) $a_{11}A_{11}+a_{12}A_{12}+a_{13}A_{13}$
Answer: d (key); mine agrees (a, b are 0: alien cofactors).

Q14 [t=01:58] [CLASS] $A=\begin{bmatrix}1&2+3i&3+i\\2-3i&2&1+2i\\3-i&1-2i&5\end{bmatrix}$, then A is
a) Hermitian matrix b) skew-Hermitian matrix c) Nilpotent d) Idempotent
Answer: a (key); mine agrees ($A^{*}=A$, sympy).

Q15 [t=02:00] [CLASS] If the number of available constraints is 3 and the number of parameters to be optimized is 4, then
a) The objective function can be optimized b) The constraints are short in number c) The soln. is problem oriented d) The soln. can be only maximized
Answer: b (key). (Fewer constraints than decision variables.)

Q16 [t=02:00] [CLASS] If the vectors $\hat i-2x\hat j-3y\hat k$ and $\hat i+3x\hat j+2y\hat k$ are orthogonal to each other, then the locus of point $(x,y)$ is
a) circle b) ellipse c) parabola d) hyperbola
Answer: a (key); mine agrees: $1-6x^2-6y^2=0$.

Q17 [t=02:00] [CLASS] $\hat i\times(\vec r\times\hat i)+\hat j\times(\vec r\times\hat j)+\hat k\times(\vec r\times\hat k)=$
a) $\vec r$ b) $2\vec r$ c) $3\vec r$ d) $\vec 0$
Answer: b (key); mine agrees: each term $=\vec r-(\hat i\cdot\vec r)\hat i$; sum $=3\vec r-\vec r$.

Q18 [t=02:00] [CLASS] $(\vec a\times\vec b)\times(\vec a\times\vec c)=$
a) $[\vec a\,\vec b\,\vec c]$ b) 0 c) $[\vec a\,\vec b\,\vec c]\vec a$ d) $[\vec a\,\vec b\,\vec c]^2$
Answer: c (key); mine agrees.

Q19 [t=02:00] [CLASS] The value of $\int_C\vec F\cdot d\vec r$ if $\vec F=x^2\hat i+y^3\hat j$ and C is the arc of the parabola $y=x^2$ in xy plane from (0,0) to (1,1)
a) 7/5 b) 7/12 c) 3/5 d) 3/4
Answer: b (key); mine agrees: $\int_0^1(x^2+2x^7)dx=\frac13+\frac14$.

Q20 [t=02:00] [CLASS] $\iint_S\nabla r^2\cdot\hat n\,dS$, if V is volume enclosed by a surface S, is
a) 4V b) V c) 5V d) 6V
Answer: d (key); mine agrees: divergence theorem, $\nabla^2 r^2=6$.

Q21 [t=02:00] [CLASS] $\lim_{x\to0}\frac{1+e^{-1/x}}{1-e^{-1/x}}$ is equal to
a) 1 b) $-1$ c) 0 d) does not exist
Answer: d (key); mine agrees: RHL $=1$, LHL $=-1$.

Q22 [t=02:00] [CLASS] If $y=2t+5$, then $\frac{dy}{dx}$ is equal to
a) 2 b) 0 c) 5 d) not defined
Answer: d (key). Mine: no relation between t and x is given, so $dy/dx$ cannot be found; d is the intended answer (if t is independent of x one could argue 0; the question is poorly posed).

Q23 [t=03:04] [CLASS] If $v=x^7\sin(y/x)$ then $xv_x+yv_y=$
a) 7v b) v c) 2v d) 14v
Answer: a (key); mine agrees (Euler, degree 7; sympy).

Q24 [t=03:04] [CLASS] Slope of tangent to the curve $y=\int_0^x\frac{dx}{1+x^3}$ at the point whose abscissa is 1 is
a) 2 b) 1/2 c) 3 d) 1/3
Answer: b (key); mine agrees: $y'=\frac{1}{1+x^3}=\frac12$.

Q25 [t=03:04] [CLASS] $\int\sec^4x\tan x\,dx=$
a) $\frac{\sec^3x}{3}+c$ b) $\frac{\sec^4x}{4}+c$ c) $\frac{\tan^4x}{4}+c$ d) $\frac{\cos^4x}{4}+c$
Answer: b (key); mine agrees ($u=\sec x$, $du=\sec x\tan x\,dx$).

Q26 [t=03:04] [CLASS] $\lim_{n\to\infty}\sum_{r=1}^{n}\frac{r^3}{r^4+n^4}=$
a) $\frac12\log2$ b) $\frac13\log2$ c) $\frac14\log3$ d) $\frac14\log2$
Answer: d (key); mine agrees: $\int_0^1\frac{x^3}{1+x^4}dx=\frac14\ln2$.

Q27 [t=03:58] [CLASS] $\int_{?}^{\pi/2}\cos^4x\,dx=$ [lower limit partly illegible]
a) $\frac{\pi}{6}$ b) $2\pi$ c) $\frac{5\pi}{16}$ d) $\frac{3\pi}{16}$
Answer: d (key); with lower limit 0, mine agrees (Wallis: $\frac34\cdot\frac12\cdot\frac{\pi}{2}$).

Q28 [t=03:58] [CLASS] The region bounded by the parabola $y=x^2$ and the line $y=2x$ in the first quadrant is revolved about y-axis, then volume of solid
a) $\frac{4\pi}{3}$ b) $\frac{8\pi}{3}$ c) $\frac{10}{\pi}$ d) $\frac{13\pi}{3}$
Answer: b (key); mine agrees: shells $2\pi\int_0^2x(2x-x^2)dx$.

Q29 [t=03:58] [CLASS] The degree of differential eqn. $\left(\frac{d^2y}{dx^2}\right)^{2/3}+4-3\frac{dy}{dx}=0$ is
a) 2 b) 1 c) 3 d) 4
Answer: a (key); mine agrees: $(y'')^2=(3y'-4)^3$.

Q30 [t=04:00] [CLASS] The complementary function of differential eqn. $(D-3)^2y=\sin x+x^2$
a) $c_1c^{3x}+c_2e^{3x}$ b) $(c_1+c_2x)e^{3x}$ c) $c_1\cos3x+c_2\cos3x$ d) $c_1e^{3x}+c_2e^{-3x}$
Answer: b (key); mine agrees (repeated root 3).

Q31 [t=04:00] [CLASS] The mean of 50 observation is 36, if two observation 30 and 42 are to be excluded, then the mean of the remaining observation will be
a) 36 b) 30 c) 48 d) 50
Answer: a (key); mine agrees: $(1800-72)/48=36$.

Q32 [t=04:00] [CLASS] Successive trials in binomial distribution are
a) dependent b) independent c) equally likely d) mutually exclusive
Answer: b (key).

Q33 [t=04:00] [CLASS] $\sin\theta+\cos\theta$ is maximum when $\theta$ equals
a) 30° b) 45° c) 60° d) 90°
Answer: b (key); mine agrees ($\sqrt2\sin(\theta+45^\circ)$).

Q34 [t=04:00] [CLASS] If $\tan\theta=-\frac{1}{3}$ [radical lost; overbar suggests $-\frac{1}{\sqrt3}$], then general solution of the eqn.
a) $2n\pi\pm\pi/6$ b) $n\pi+(-1)^n\pi/6$ c) $n\pi+\pi/6$ d) $n\pi-\pi/6$
Answer: d (key); correct for $\tan\theta=-\frac{1}{\sqrt3}$.

Q35 [t=04:00] [CLASS] $4\sin^{-1}x+\cos^{-1}x=\pi$, then $x=$
a) 0 b) $\frac12$ c) $\frac{3}{2}$ [likely $\frac{\sqrt3}{2}$] d) $\frac{1}{2}$ [likely $-\frac12$ or $\frac{1}{\sqrt2}$; partly illegible]
Answer: b (key); mine agrees: $3\sin^{-1}x+\frac{\pi}{2}=\pi \Rightarrow \sin^{-1}x=\frac{\pi}{6}$.

Q36 [t=04:00] [CLASS] In $\triangle ABC$, if $a=2x$, $b=2y$ and $\angle C=120^\circ$, then area of triangle is
a) xy b) xy 3 [i.e. $\sqrt3\,xy$] c) 3xy d) 2xy
Answer: b (key); mine agrees: $\frac12(2x)(2y)\sin120^\circ=\sqrt3xy$.

Q37 [t=04:00] [CLASS] If $f(x)=x$ for $0<x<2\pi$, then fourier coefficient $a_n$ is
a) $\pi$ b) $2\pi$ c) $3\pi$ d) $4\pi$
Answer: b (key). Mine: $a_n=0$ for $n\ge1$; the key is $a_0=\frac1\pi\int_0^{2\pi}x\,dx=2\pi$, so the stem should read $a_0$ (corrected: $a_0$).

Q38 [t=05:06] [CLASS] Laplace transform of $\frac{\sin t}{t}$ is
a) $\frac{\pi}{2}-\cos^{-1}s$ b) $\frac{\pi}{2}-\tan^{-1}s$ c) $\sin^{-1}s$ d) $\frac{\pi}{2}-\sin^{-1}s$
Answer: b (key); mine agrees ($\tan^{-1}(1/s)$, sympy).

Q39 [t=05:06] [CLASS] Inverse Laplace transform of $\frac{1}{(s-2)(s+4)}$ is
a) $\frac16e^{2t}+\frac16e^{-4t}$ b) $\frac16e^{2t}-\frac16e^{-4t}$ c) $\frac16e^{4t}+e^{2t}$ d) $e^{2t}-e^{-4t}$
Answer: b (key); mine agrees (sympy).

Q40 [t=05:06] [CLASS] Which of the following is not correct.
a) $\log_{10}10=1$ b) $\log(2+3)=\log2+\log3$ c) $\log_{10}1=0$ d) $\log(1+2+3)=\log1+\log2+\log3$
Answer: b (key); mine agrees ($\log5\ne\log6$; d is true since $1+2+3=1\cdot2\cdot3$).

English [5 x 1 = 5] (Section A, Communication English):

Q41 [t=06:04] [CLASS] Since the deregulation of airlines, delays at the nation's increasingly busy airports have increased by 25 percent. To combat this problem, more of the take off and landing slots at the busiest airport must be allocated to commercial airlines. (question prompt not printed; it is a "weaken" item)
a) The major causes of delays at the nation's busiest airports are bad weather and overtaxed air traffic control equipment. b) Since airline deregulation began, the number of airplanes in operation has increased by 25 percent c) Over 60 percent of the takeoff and landing slots at the nation's busiest airports are reserved for commercial airlines. d) After a small Midwestern airport doubled its allocation of takeoff and landing slots, the number of delays that were reported decreased by 50 percent.
Answer: a (key).

Q42 [t=06:04] [CLASS] In virtual[ly] any industry, technological improvements increase labor productivity, which is the output of goods and services per person hour worked. In Parland's industries, labor productivity is significantly higher than it is [in] Vergia's industries. Clearly, therefore, Parland's industries must, on the whole, be further advanced technologically than Vergia's are. The argument is most vulnerable to which of the following criticisms?
a) It offers a conclusion that is no more than a paraphrase of the one of the pieces of information provided in its support. b) It presents as evidence in support of a claim information that is inconsistent with other evidence presented in support of the same claim. c) It takes a condition to be the effect of something that happened only after the condition already existed. d) It makes a distinction that presupposes the truth of the conclusion that is to be established.
Answer: c (key). Disagreement: the flaw is treating one possible cause (technology) as the only cause of higher productivity. In the original GMAT item that is option (C) "It takes one possible cause of a condition to be the actual cause...", which this set omitted; the key kept the letter c, which now points to a different statement. None of the four printed options is correct; the key is wrong for the printed options.

Q43 [t=07:04] [CLASS] Suicide is the outcome of man's difficulty to ........ himself in society, so he does not fe[e]l isolated.
a) materialize b) seclude c) homogenize d) secure e) integrate
Answer: e (key); mine agrees.

Q44 [t=07:04] [CLASS] (error spotting) The programme which / a) came on television / b) these days in the evenings / c) is very interesting / d) no error
Answer: b (key). Mine: a. The error is the verb "came", which should be "comes" because "these days" describes a present habit. The key marks the time phrase instead. I think a is right, since the wrong word is in part a.

Q45 [t=07:04] [CLASS] Select the lettered pair that has the same relationship as the original pair of words. Bush : Forest
a) Grass : tree b) Hillock : mountain c) Ant : elephant d) Hare : animal
Answer: b (key).

**Off-syllabus**: none.

## Video: Mathematics Practise Question Set - 1 (https://www.youtube.com/watch?v=xrp2cZ6B7SM)

Same format as Set 2: a typed model paper, header "INSTITUTE OF ENGINEERING / TRIBHUVAN UNIVERSITY /
2080-01-06 / Subject: Math & English / Time: 1 hour / Full Marks: 50", "Mathematics [40 x 1 = 40]"
and "English [5 x 1 = 5]", then an "ANSWERS 2080-01-06" key (t=08:08). The screen does not call
it a past paper, so all items are `CLASS`. Some radicals were lost in rendering (Q3, Q7, Q30); noted
where it matters.

**Notes**: none taught (questions and answer key only).

**Syllabus topic**: Mathematics B (sets/functions, 2D/3D geometry, algebra, matrices/eigenvalues,
vector algebra incl. reciprocal system, vector calculus, calculus, ODE, statistics/probability,
trigonometry, Laplace/Fourier) and Section A Communication English.

Q1 [t=00:16] [CLASS] If $A=\{\phi\}$, then $P(A)$ is equal to
a) $\{\phi\}$ b) $\{\phi,\{\phi\}\}$ c) $\phi$ d) $\{\phi,\{\phi\},\{\phi,\{\phi\}\}\}$
Answer: b (key); mine agrees.

Q2 [t=00:16] [CLASS] The range of function $f(x)=\frac{1+x^2}{x^2}$
a) $[0,1]$ b) $(0,1)$ c) $(1,\infty)$ d) $[1,\infty)$
Answer: c (key); mine agrees: $f=1+\frac{1}{x^2}>1$.

Q3 [t=00:16] [CLASS] If the eccentricity of ellipse is $\frac12$ [radical probably lost: $\frac{1}{\sqrt2}$], then its latus rectum is equal to
a) minor axis b) semi-minor axis c) major axis d) semi-major axis
Answer: d (key). Mine: latus rectum $=\frac{2b^2}{a}=2a(1-e^2)$. With $e=\frac{1}{\sqrt2}$ it is $a$, the semi-major axis, so d. With $e=\frac12$ as printed it is $\frac{3a}{2}$, which matches no option. The key is correct for $e=1/\sqrt2$.

Q4 [t=00:16] [CLASS] A line makes angle $\alpha,\beta,\gamma$ with co-ordinate axes. If $\alpha+\beta=90^\circ$, then $\gamma$ is equal to
a) 0° b) 90° c) 60° d) 45°
Answer: b (key); mine agrees: $\cos^2\alpha+\sin^2\alpha+\cos^2\gamma=1 \Rightarrow \cos\gamma=0$.

Q5 [t=00:16] [CLASS] Centre of sphere through $(0,0,0),(a,0,0),(0,b,0),(0,0,c)$ is
a) (0,0,0) b) (a,b,c) c) (a/2,b/2,c/2) d) (a/b, b/3, c/3)
Answer: c (key); mine agrees.

Q6 [t=01:30] [CLASS] The value of k for which the roots of the equation $x^2-kx+k+1=0$ are in the ratio 2:3 is
a) k=6 b) k=-6 c) k=5 d) k=-5
Answer: c (key); mine agrees: roots $2m,3m$: $5m=k$, $6m^2=k+1 \Rightarrow k=5$ (or $-\frac56$).

Q7 [t=01:30] [CLASS] Principal value of argument of complex number $-1-i\sqrt3$ (radical lost on screen)
a) $-\frac{\pi}{3}$ b) $\frac{2\pi}{3}$ c) $-\frac{2\pi}{3}$ d) $\frac{\pi}{3}$
Answer: c (key); mine agrees (third quadrant, sympy $-2\pi/3$).

Q8 [t=01:30] [CLASS] $p^{th}$ term of an A.P is q, $q^{th}$ term is p, then $r^{th}$ term is
a) p+q+r b) pqr c) p+q-r d) (p+q)r
Answer: c (key); mine agrees ($d=-1$, $a=p+q-1$).

Q9 [t=01:30] [CLASS] The no. of diagonals that can be drawn by joining the vertices of a heptagon is
a) 14 b) 21 c) 7 d) 28
Answer: a (key); mine agrees: $\binom72-7=14$.

Q10 [t=01:30] [CLASS] Solution of $\left|x+\frac1x\right|>2$ is
a) $\mathbb R-\{0\}$ b) $\mathbb R-\{-1,0,1\}$ c) $\mathbb R-\{1\}$ d) $\mathbb R-\{1,1\}$
Answer: c (key). Mine: b. $|x+1/x|\ge2$ for all $x\ne0$, with equality at $x=\pm1$; so the solution set is $\mathbb R\setminus\{-1,0,1\}$ (sympy). The key is wrong: $x=-1$ and $x=0$ also fail.

Q11 [t=01:30] [CLASS] If $A=\begin{bmatrix}ab&b^2\\-a^2&-ab\end{bmatrix}$ (rendered "2" and "-ab" in the bottom row; partly garbled), then A is
a) idempotent b) involuntary [involutory] c) nilpotent d) scalar
Answer: c (key); mine agrees: $A^2=0$ (sympy).

Q12 [t=01:58] [CLASS] If $A=\begin{bmatrix}1&2\\-8&11\end{bmatrix}$ has the eigen values of 3 and 9, then eigen values of $A^3$ are
a) 3, 80 b) 9, 27 c) 27, 729 d) 9, 81
Answer: c (key); mine agrees.

Q13 [t=01:58] [CLASS] If $\vec a,\vec b$ are diagonal of a parallelogram, then the vector area of parallelogram is
a) $\frac12(\vec a\times\vec b)$ b) $\frac12|\vec a\times\vec b|$ c) $\vec a\times\vec b$ d) $\frac14(\vec a\times\vec b)$
Answer: a (key); mine agrees.

Q14 [t=02:00] [CLASS] $[\vec b\times\vec c\;\;\vec c\times\vec a\;\;\vec a\times\vec b]=$ (screen: "c x b", typo)
a) $[\vec a\,\vec b\,\vec c]$ b) $2[\vec a\,\vec b\,\vec c]$ c) $[\vec a\,\vec b\,\vec c]^2$ d) 0
Answer: c (key); mine agrees.

Q15 [t=02:00] [CLASS] If $\vec a,\vec b,\vec c$ and $\vec a',\vec b',\vec c'$ are reciprocal system of vectors, then $\vec a\times\vec a'+\vec b\times\vec b'+\vec c\times\vec c'=$
a) 1 b) 0 c) 3 d) abc
Answer: b (key); mine agrees (the zero vector).

Q16 [t=02:00] [CLASS] If $\vec F=(x+2y+az)\hat i+(bx-3y-z)\hat j+(4x+cy+2z)\hat k$ is irrotational, then value of a, b, c are
a) 4, 2, -1 b) 2, 3, 4 c) 1, 2, 5 d) 0, 1, 2
Answer: a (key); mine agrees (curl = 0, sympy).

Q17 [t=02:00] [CLASS] $\iint_S(ax\hat i+by\hat j+cz\hat k)\cdot\hat n\,dS$ where S is surface of sphere $x^2+y^2+z^2=1$
a) $\frac{4\pi}{3}(a+b+c)$ b) $\frac{\pi}{3}(a+b+c)$ c) $a+b+c$ d) $\frac{2\pi}{3}(a+b+c)$
Answer: a (key); mine agrees (divergence theorem).

Q18 [t=02:00] [CLASS] If f(x) is differentiable function, then $\lim_{x\to a}\frac{af(x)-xf(a)}{x-a}$ equals
a) $af'(a)-f(a)$ b) $af(a)+f'(a)$ c) $af'(a)+f(a)$ d) $af(a)+f'(a)$
Answer: a (key); mine agrees (L'Hopital).

Q19 [t=02:00] [CLASS] If $pv=81$, then $\frac{dp}{dv}$ at $v=9$ is equal to
a) 1 b) -1 c) 2 d) -2
Answer: b (key); mine agrees: $-81/v^2=-1$.

Q20 [t=02:00] [CLASS] If $v=x^3+y^3+z^3-3xyz$ then $xv_x+yv_y+zv_z=$
a) 0 b) 2v c) 3v d) v
Answer: c (key); mine agrees (homogeneous degree 3).

Q21 [t=03:08] [CLASS] For the curve $x=t^2-1$, $y=t^2-t$, tangent is parallel to x-axis where,
a) t=0 b) t=1/3 c) t=1/2 d) t=-1/3
Answer: c (key); mine agrees: $dy/dt=2t-1=0$.

Q22 [t=03:08] [CLASS] The function $f(x)=e^x+e^{-x}$ has
a) one minimum point b) one max. point c) many extreme points d) no extreme point
Answer: a (key); mine agrees (min at x = 0).

Q23 [t=03:08] [CLASS] $\int e^x(\tan x+\log\sec x)\,dx=$
a) $e^x\log\sec x+c$ b) $e^x\tan x+c$ c) $e^x\sec x+c$ d) $e^x\log x+c$
Answer: a (key); mine agrees ($\int e^x(f+f')=e^xf$).

Q24 [t=03:08] [CLASS] $\int_0^{\pi/2}\sin^3x\cos^5x\,dx=$
a) 1/25 b) 1/24 c) 1/20 d) 1/8
Answer: b (key); mine agrees (sympy).

Q25 [t=03:08] [CLASS] Solution of differential equation $x\,dy-y\,dx=0$ represents
a) a rectangular hyperbola b) parabola whose vertex is at origin c) st. line d) circle
Answer: c (key); mine agrees ($y=cx$).

Q26 [t=04:00] [CLASS] Complementary function of differential equation $(D-3)^2y=\sin x$
a) $c_1e^{3x}+c_2e^{3x}$ b) $(c_1+c_2x)e^{3x}$ c) $c_1\cos3x+c_2\sin3x$ d) $c_1\cos x+c_2\sin x$
Answer: b (key); mine agrees.

Q27 [t=04:00] [CLASS] If there are 5 red balls, 6 green balls and 7 blue balls in a box, if one ball is drawn randomly, what is the probability that it is either red or blue?
a) 5/6 b) 5/9 c) 3/4 d) 2/3
Answer: d (key); mine agrees: 12/18.

Q28 [t=04:02] [CLASS] Which of the following is the stable measurement of central tendency?
a) median b) mean c) mode d) range
Answer: b (key).

Q29 [t=04:02] [CLASS] $\sin^{-1}\left(\frac{2x}{1+x^2}\right)=2\tan^{-1}x$ is valid for
a) all $x\in\mathbb R$ b) $|x|\le1$ c) $|x|\ge1$ d) $x\ge0$
Answer: b (key); mine agrees.

Q30 [t=04:02] [CLASS] General value of $\theta$ which satisfies $\sin\theta=-\frac{\sqrt3}{2}$ and $\cos\theta=\frac12$ (radical visible as a stray sign)
a) $n\pi+\frac{5\pi}{3}$ b) $2n\pi+\frac{\pi}{4}$ c) $2n\pi+\frac{5\pi}{3}$ d) $2n\pi-\frac{5\pi}{3}$
Answer: c (key); mine agrees (fourth quadrant; both conditions need period $2\pi$).

Q31 [t=04:02] [CLASS] In a $\triangle ABC$ if b = 2, B = 30° (screen "b = 30°", corrected: B), then the area of circum circle of $\triangle ABC$ in square units is
a) $\pi$ b) $2\pi$ c) $4\pi$ d) $6\pi$
Answer: c (key); mine agrees: $R=\frac{b}{2\sin B}=2$, area $4\pi$.

Q32 [t=04:02] [CLASS] The Laplace transform of $te^{2t}\sin4t$ is
a) $\frac{8s}{(s^2+16)^2}$ b) $\frac{8(s-2)}{s^2-4s+2}$ c) $\frac{8}{(s^2-4s+20)^2}$ d) $\frac{8(s-2)}{s^2+16}$
Answer: b (key). Mine: $\frac{8(s-2)}{(s^2-4s+20)^2}$ (sympy), which matches none of the printed options. The key b has the right numerator but a misprinted denominator. Mine is the correct transform; choose b only as the closest option.

Q33 [t=05:08] [CLASS] Inverse Laplace transform of $\frac{s}{s^2-9}$ is
a) $\sin3t$ b) $\cos3t$ c) $\sin\lambda3t$ d) $\cos\lambda3t$
Answer: d (key); "cos λ 3t" is a garbled $\cosh3t$; mine agrees: $\cosh3t$ (sympy $\frac{e^{3t}+e^{-3t}}{2}$).

Q34 [t=05:08] [CLASS] If $f(x)=|x|$ for $-\pi<x<\pi$, then Fourier coefficient $a_0$ is
a) 0 b) $\pi$ c) $\frac{\pi}{2}$ d) $2\pi$
Answer: b (key); mine agrees with $a_0=\frac1\pi\int_{-\pi}^{\pi}|x|dx=\pi$ (the constant term is then $a_0/2=\pi/2$).

Q35 [t=05:08] [CLASS] If a, b, c are in G.P, then $\log_m a,\log_m b,\log_m c$ are
a) A.P b) G.P c) H.P d) Can not be determined
Answer: a (key); mine agrees.

Q36 [t=05:08] [CLASS] If the lines $\frac{x-1}{2}=\frac{y-5}{3}=\frac{z-7}{1}$ and $\frac{x}{4}=\frac{y-6}{6}=\frac{z-1}{k}$ are parallel, then k =
a) 4 b) 5 c) 10 d) 2
Answer: d (key); mine agrees (direction ratios proportional).

Q37 [t=05:08] [CLASS] Integrating factor of the differential equation $x\frac{dy}{dx}+5y=x^3$ is
a) x b) $\frac5x$ c) $x^5$ d) $\frac15x$
Answer: c (key); mine agrees: $e^{\int5/x}=x^5$.

Q38 [t=05:08] [CLASS] The area between the parabola $y^2=4ax$ and its latus rectum
a) $\frac83a$ b) $\frac83a^2$ c) $\frac43a$ d) $\frac43a^2$
Answer: b (key); mine agrees.

Q39 [t=06:00] [CLASS] If $a\ne0$ and $\begin{vmatrix}a&b&0\\0&a&b\\b&0&a\end{vmatrix}=0$, then
a) a is cube root of unity b) b is a cube root of unity c) a/b is cube root of unity d) a/b is cube root of -1
Answer: d (key); mine agrees: $\det=a^3+b^3=0$.

Q40 [t=06:00] [CLASS] If $f(x)=\frac{\sin x\cos x}{\tan x+\cot x}$, then f(x) is
a) even b) Odd c) both even and odd d) neither even nor odd
Answer: a (key); mine agrees: $f=\sin^2x\cos^2x$.

English [5 x 1 = 5]:

Q41 [t=06:04] [CLASS] A computer equipped with signature-recognition software, which restricts access to a computer to those people whose signatures are on file, identi[fi]es a person's signature by analyzing not only the form of the signature but also such characteristics as pen pressure and signing speed. Even the most adept forgers cannot duplicate all of the characteristics the program analyzes. Which of the following can be logically concluded from the passage above?
a) The time it takes to record and analyze a signature makes the software impractical for everyday use. b) Computers equipped with the software will soon be installed in most banks c) Nobody can gain access to a computer equipped with the software solely by virtue of skill at forging signatures. d) In many cases even authorized users are denied legitimate access to computers equipped with the software.
Answer: c (key).

Q42 [t=06:04] [CLASS] A certain automaker aims to increase its market share by deeply discounting its vehicles' prices for the next several months. The discounts will cut into profits, but because they will be heavily advertised the manufacturer's cars [will gain visibility]. In the longer term, the automaker envisions that customers initially attracted by the discounts may become loyal customers. In assessing the plan's chances of achieving its aim, it would be most useful to know which of the following?
a) Whether the automaker's competitors are likely to respond by offering deep discounts on their own products b) Whether the advertisements will be created by the manufacture's current advertising agency c) Whether some of the automaker's models will be more deeply discounted than others d) Whether the automaker will be able to cut costs sufficiently to maintain profit margins even when the discounts are in effect e) Whether an alternative strategy might enable the automaker to enhance its profitability while holding a constant or diminishing share of the market.
Answer: a (key).

Q43 [t=07:04] [CLASS] Ironically, the foreign affairs policies of democracies are more likely to meet with protests than similar policies of totalitarian regimes because a democracy is ........ protest; whereas in a totalitarian regime, no one is listening.
a) impassive to b) indifferent to c) imperiled by d) sensitive to e) inured to
Answer: d (key).

Q44 [t=07:04] [CLASS] (error spotting) We should always / a) side with those who / b) are true and unselfish / c) and work for other / d) no error
Answer: d (key). Mine: c. It should read "work for others"; "work for other" is wrong. The key says no error. I think c is right, but the item may have been retyped wrongly.

Q45 [t=07:04] [CLASS] Worker and working place relationship. Example: Professor : University
a) Wine : grapes b) Volume : litre c) Lawyer : court d) Author : book
Answer: c (key).

**Off-syllabus**: none.

## Video: Electronics & Computer Engineering Question Set - 1 (https://www.youtube.com/watch?v=wlFXlByiZro)

A typed model paper scrolled on screen, header "TRIBHUVAN UNIVERSITY / INSTITUTE OF ENGINEERING /
M.E./M.Sc. Entrance Model Examination / 2080-01-05 / Subject: Electronics & Computer / Time: 1 hour /
Full Marks: 50", 50 MCQs (options A-D), "...The End...", then "Answer 2080-01-05 (Electronics &
Computer)" key (t=08:14). It is labelled a model examination, not a past paper, so all items are `CLASS`.
Section B (EC) questions.

**Notes**: none taught (questions and answer key only).

**Syllabus topic**: Section B: OOP/C++ (Q1-Q8), Discrete structure: logic, graph theory, trees (Q9-Q16),
Computer networks (Q17-Q20), Communication system: modulation, sampling, quantisation (Q21-Q25),
Electrical circuits: series/parallel, divider rules, Norton (Q26-Q30), Computer architecture (Q31-Q40),
Electronics circuits: BJT/MOSFET, op-amp integrator, oscillators (Q41-Q50).

Q1 [t=00:16] [CLASS] You define a structure type globally because ______
A. you save many lines of code by not rewriting an identical structure definition in each function that uses it B. you will never change its definition C. it is required in C++ D. All of the above
Answer: a (key); mine agrees.

Q2 [t=00:16] [CLASS] Variables declared outside a block are called ______
A. global B. universal C. stellar D. External
Answer: a (key).

Q3 [t=00:16] [CLASS] A fundamental type such as int or double is a ______
A. programmer-defined type B. complex type C. non scalar type D. scalar type
Answer: d (key).

Q4 [t=00:16] [CLASS] A normal C++ operator that acts in special ways on newly defined data types is said to be
A. glorified B. encapsulated C. Classified D. Overloaded
Answer: d (key).

Q5 [t=00:16] [CLASS] In a class specifier, data or functions designated private are accessible
A. to any function in the program B. only if you know the password C. to member functions of that class D. only to public members of the class
Answer: c (key).

Q6 [t=01:20] [CLASS] The feature in object-oriented programming that allows the same operation to be carried out differently, depending on the object, is ______
A. inheritance B. polymorphism C. over functioning D. Overriding
Answer: b (key).

Q7 [t=01:20] [CLASS] The process of extracting the relevant attributes of an object is known as
A. polymorphism B. inheritance C. abstraction D. data hiding
Answer: c (key).

Q8 [t=01:20] [CLASS] A static data member is given a value
A. within the class definition B. outside the class definition C. when the program is executed D. Never
Answer: b (key) (defined/initialised outside the class, e.g. `int X::count = 0;`).

Q9 [t=01:20] [CLASS] Which rule of inference is used in each of these arguments, "If it hails today, the local office will be closed. The local office is not closed today. Thus, it did not hailed today."
A. Modus tollens B. Conjunction C. Hypothetical syllogism D. Simplification
Answer: a (key); mine agrees ($p\to q,\ \neg q \vdash \neg p$).

Q10 [t=01:58] [CLASS] Which rule of inference is used, "Bhavika will work in an enterprise this summer. Therefore, this summer Bhavika will work in an enterprise or he will go to beach."
A. Simplification B. Conjunction C. Addition D. Disjunctive syllogism
Answer: c (key); mine agrees ($p \vdash p\lor q$).

Q11 [t=01:58] [CLASS] The maximum number of edges in a bipartite graph on 14 vertices is ______
A. 56 B. 14 C. 49 D. 87
Answer: c (key); mine agrees: $\lfloor n^2/4\rfloor = 7\cdot7=49$.

Q12 [t=01:58] [CLASS] In a ______ the degree of each and every vertex is equal.
A. regular graph B. point graph C. star graph D. euler graph
Answer: c (key). Mine: a, regular graph, which is the definition. In a star graph $K_{1,n}$ the centre has degree $n$ and every leaf has degree 1, so the key is wrong.

Q13 [t=02:04] [CLASS] The time complexity to test whether a graph is bipartite or not is said to be ______ using depth first search.
A. O(n^3) B. linear time C. O(1) D. O(n log n)
Answer: b (key) ($O(V+E)$ 2-colouring).

Q14 [t=02:04] [CLASS] In preorder traversal of a binary tree the second step is ______
A. traverse the right subtree B. traverse the left subtree C. traverse right subtree and visit the root D. visit the root
Answer: b (key) (root, left, right).

Q15 [t=02:04] [CLASS] An important application of binary tree is ______
A. Huffman coding B. stack implementation C. queue implementation D. traverse a cyclic graph
Answer: a (key).

Q16 [t=02:04] [CLASS] The spanning tree will be maximally acyclic if ______
A. one additional edge makes a cycle in the tree B. two additional edges makes a cycle in the tree C. removing one edge makes the tree cycle free D. removing two edges make the tree cycle free
Answer: a (key).

Q17 [t=02:04] [CLASS] Which of the following layers is an addition to OSI model when compared with TCP IP model?
A. Application layer B. Presentation layer C. Session layer D. Session and Presentation layer
Answer: d (key).

Q18 [t=02:04] [CLASS] In OSI model, when data is sent from device A to device B, the 5th layer to receive data at B is ______
A. Application layer B. Transport layer C. Link layer D. Session layer
Answer: d (key); mine agrees (physical, data link, network, transport, session).

Q19 [t=02:04] [CLASS] Which address is used on the internet for employing the TCP/IP protocols?
A. physical address and logical address B. port address C. specific address D. all of the mentioned
Answer: d (key).

Q20 [t=02:04] [CLASS] Transmission data rate is decided by ______
A. network layer B. physical layer C. data link layer D. transport layer
Answer: b (key).

Q21 [t=02:58] [CLASS] Bits can be sent over guided and unguided media as analog signal by ______
A. digital modulation B. amplitude modulation C. frequency modulation D. phase modulation
Answer: a (key).

Q22 [t=02:58] [CLASS] The sampling process includes methods such as
A. Filtering B. Sample and hold C. Amplifying D. None of the mentioned
Answer: b (key).

Q23 [t=02:58] [CLASS] According to Sampling theorem
A. Ts is greater than 1/2fm B. Ts is lesser than 1/2fm C. Ts is equal to 1/2fm D. Ts is lesser than or equal to 1/2fm
Answer: d (key); mine agrees: $f_s\ge2f_m \iff T_s\le\frac{1}{2f_m}$.

Q24 [t=02:58] [CLASS] In quantization process, the amount of quantization noise is ...... to number of levels.
A. Directly proportional B. Inversely proportional C. Independent D. None of the mentioned
Answer: b (key) (step $\Delta=\frac{2V}{L}$ shrinks as L grows).

Q25 [t=03:58] [CLASS] Signal to noise ratio increases as ______ increases.
A. Quantization level B. Square of quantization level C. Square root of quantization level D. None of the mentioned
Answer: b (key); mine agrees: noise power $\frac{\Delta^2}{12}\propto\frac{1}{L^2}$, so SQNR $\propto L^2$.

Q26 [t=03:58] [CLASS] If there are 3 Resistors R1, R2 and R3 in series and V is total voltage and I is total current then Voltage across R2 is
A. $VR_3/(R_1+R_2+R_3)$ B. $VR_2/(R_1+R_2+R_3)$ C. $VR_1/(R_1+R_2+R_3)$ D. V
Answer: b (key) (voltage divider).

Q27 [t=04:04] [CLASS] For a parallel connected resistor R1, R2 and a voltage of V volts. Current across the first resistor is given by
A. $IR_1$ B. $IR_2$ C. $IR_1/(R_1+R_2)$ D. $IR_2/(R_1+R_2)$
Answer: d (key) (current divider).

Q28 [t=04:04] [CLASS] Why is current division necessary?
A. In series current is the same B. In parallel current differs C. Because the voltage is also different D. Because of Kirchhoff's laws.
Answer: b (key).

Q29 [t=04:04] [CLASS] $R_1=1\Omega$, $R_2=3\Omega$, $R_3=5\Omega$ and $R_4=7\Omega$ connected in parallel. Total Current = 23 A. Then V, I1, I2 = ?
A. 12.26 V, 1.725, 2.875 B. 12.23 V, 2.875, 1.725 C. 11.26 V, 1.95, 1.74 D. 11.23 V, 1.74, 1.95
Answer: a (key). Mine: $R_{eq}=\left(1+\frac13+\frac15+\frac17\right)^{-1}=\frac{105}{176}=0.5966\ \Omega$, $V=23R_{eq}=13.72$ V, $I_1=13.72$ A, $I_2=4.57$ A ($I_3=2.74$, $I_4=1.96$). None of the options is correct, and option a cannot be right because it gives $I_1=1.725 \ne V/R_1$. The question data or options seem to be mistyped. Mine is right for the printed data.

Q30 [t=04:04] [CLASS] Norton's equivalent circuit consists of a ______
A. Voltage source in series with a resistor B. Current source in parallel with a resistor C. Both voltage and current sources D. Current source in series with a resistor
Answer: b (key).

Q31 [t=04:04] [CLASS] In micro-programmed approach, the signals are generated by ______
A. Machine instructions B. System programs C. Utility tools D. None of the mentioned
Answer: a (key).

Q32 [t=04:04] [CLASS] A sequence of control words corresponding to a control sequence is called ______
A. Micro routine B. Micro function C. Micro procedure D. None of the mentioned
Answer: a (key).

Q33 [t=04:04] [CLASS] A common measure of performance is ______
A. Price/performance ratio B. Performance/price ratio C. Operation/price ratio D. None of the mentioned
Answer: a (key).

Q34 [t=04:04] [CLASS] The techniques which move the program blocks to or from the physical memory is called as ______
A. Paging B. Virtual memory organisation C. Overlays D. Framing
Answer: b (key).

Q35 [t=04:58] [CLASS] The logic operations are implemented using ______ circuits.
A. Bridge B. Logical C. Combinatorial D. Gate
Answer: c (key).

Q36 [t=04:58] [CLASS] In full adders the sum circuit is implemented using ______
A. And & or gates B. NAND gate C. XOR D. XNOR
Answer: c (key) ($S=A\oplus B\oplus C_{in}$).

Q37 [t=04:58] [CLASS] If a unit completes its task before the allotted time period, then ______
A. It'll perform some other task in the remaining time B. Its time gets reallocated to a different task C. It'll remain idle for the remaining time D. None of the mentioned
Answer: c (key) (pipeline stage waits for the clock).

Q38 [t=05:48] [CLASS] The technique used to store programs larger than the memory is ______
A. Overlays B. Extension registers C. Buffers D. Both Extension registers and Buffers
Answer: a (key).

Q39 [t=05:48] [CLASS] The two phases of executing an instruction are ______
A. Instruction decoding and storage B. Instruction fetch and instruction execution C. Instruction execution and storage D. Instruction fetch and Instruction processing
Answer: b (key).

Q40 [t=06:04] [CLASS] When using Branching, the usual sequencing of the PC is altered. A new instruction is loaded which is called as ______
A. Branch target B. Loop target C. Forward target D. Jump instruction
Answer: a (key).

Q41 [t=06:04] [CLASS] The application of a CC configured transistor is ______
A. voltage multiplier B. level shifter C. rectification D. impedance matching
Answer: d (key) (emitter follower: high $R_{in}$, low $R_{out}$).

Q42 [t=06:04] [CLASS] The point on the DC load line which is represented by 'Q' is called ______
A. cut off point B. cut in point C. breakdown point D. operating point
Answer: d (key).

Q43 [t=06:04] [CLASS] The input resistance is given by ______
A. $\Delta V_{CE}/\Delta I_B$ B. $\Delta V_{BE}/\Delta I_B$ C. $\Delta V_{BE}/\Delta I_C$ D. $\Delta V_{BE}/\Delta I_E$
Answer: b (key) (CE input resistance at constant $V_{CE}$).

Q44 [t=06:04] [CLASS] The small amount of current which flows even when base current $I_B=0$ is called ______
A. IBEO B. ICBO C. ICEO D. IC
Answer: c (key) ($I_{CEO}=(1+\beta)I_{CBO}$).

Q45 [t=06:04] [CLASS] A transistor is connected in CB configuration. The emitter voltage is changed by 200 mV, the emitter [current] by 5 mA. During this transition the collector base voltage is kept constant. What is the input dynamic resistance?
A. 30 Ω B. 60 Ω C. 40 Ω D. 50 Ω
Answer: c (key); mine agrees: $r_i=\frac{\Delta V_{EB}}{\Delta I_E}=\frac{0.2}{0.005}=40\ \Omega$.

Q46 [t=06:04] [CLASS] In which region a transistor acts as a closed switch?
A. cut off region B. inverted region C. active region D. saturated region
Answer: d (key).

Q47 [t=07:28] [CLASS] In which of the following configuration does a MOSFET work as an amplifier?
A. Common Source (CS) B. Common Gate (CG) C. Common drain (CD) D. All of the mentioned
Answer: d (key).

Q48 [t=07:28] [CLASS] The slope of the frequency response of an integrator is
A. Linear with negative slope B. Linear with positive slope C. Exponential increase D. Exponential decrease
Answer: a (key) ($|A|=\frac{1}{\omega RC}$: $-20$ dB/decade on a log-log plot).

Q49 [t=07:28] [CLASS] Which of the following expression depicts Barkhausen criteria?
A. $A\beta=1$ B. $A\beta=0$ C. $A\beta<1<A\beta$ D. $A\beta<1$
Answer: a (key) ($|A\beta|=1$, phase $0^\circ$ or $360^\circ$).

Q50 [t=07:28] [CLASS] In order to start up, a feedback oscillator requires ______
A. unity feedback equal to 1 B. negative feedback less than 1 C. positive feedback greater than 1 D. no feedback
Answer: c (key) (loop gain > 1 at start-up, settling to 1).

**Off-syllabus**: none.

## Video: IOE MSc Entrance Discussion 2079/80 (https://www.youtube.com/watch?v=UY6BNhC6Zcc)

A scrolled walk-through of the IOE M.Sc. admission information brochure (2079/80 cycle), with no
questions and no board work. About 26 distinct screens (pages 1-16 of the brochure). Speech not used.

**Notes** (exam facts shown on screen, all consistent with README "Entrance syllabus"):
- Exam format (brochure section 2.2 and section 3): a Computer Based Multiple Choice exam of
  2 hours with two sections. Section A has 45 questions for 50 marks. Section B is the stream
  course: 50 questions of 1 mark each. All questions are in English. 10% negative marking per wrong
  answer. Non-programmable calculators are allowed, but candidates must bring their own and may not
  exchange them. Candidates must secure the minimum marks prescribed by the Faculty Board of IOE.
- Section A (bachelor-level depth): Communication English [10]: Critical Reasoning [6] (text
  completion/sentence equivalence 2x1, reading passages 2x2), Error Analysis [2x1], Analogies
  [2x1]. Mathematics [40x1]: "Mathematics - A (B-Arch)" and "Mathematics - B (for all except
  B-Arch)". For Mathematics B the screen shows Basic Mathematics [3], Algebra [8] (incl. eigenvalues,
  diagonalization, linear programming), Vector Analysis [6] (incl. line, surface and volume
  integrals), Calculus [12], Elementary Statistics and Probability [3], Elementary Trigonometry,
  Logarithm [4], Transforms: Laplace transform, Fourier series [4].
- Section B depth is B.E./B.Arch level of T.U. The EC syllabus page shows Computer Architecture [10],
  Computer Networks [5], Communication System [4], Object Oriented Programming Language [8], Discrete
  Structure [8] (and the electronics items above them), matching README Section B.
- Intake (Table-I): each programme has 5 regular merit, 1 IOE reserved, 6 full fee and 8 sponsored
  seats, 20 in total. Programmes with RA/TA have 5, 1, 6, 12 (24 in total). One regular and one
  full-fee seat are reserved for female candidates. A quarter of the sponsored quota goes to foreign
  students. Two seats are reserved for permanent TU/IOE staff and their children (Faculty Board
  decision 351, 2078/07/15). If 60% of the full-fee plus sponsored seats are not filled in the first
  phase, the programme is suspended for that year.
- EC-relevant programmes (Table-II): at Pulchowk, Information & Communication Engineering (2001),
  Computer System and Knowledge Engineering (2012), and Computer Engineering, specialisation in Data
  Science and Analytics (2020). At Thapathali, Informatics and Intelligent Systems Engineering (2020).
  At Paschimanchal, Communications and Knowledge Engineering (2014). Entrance stream EC; prerequisite
  B.E. (Electronics/Computer/Electrical & Electronics/Software/IT) or equivalent, as listed per
  programme.
- Result publication: the brochure gives 21 Falgun 2079 (5 March 2023) on https://entrance.ioe.edu.np/.

**Questions**: none shown.

**Syllabus topic**: exam pattern and the whole entrance syllabus (Section A and Section B, EC).

**Off-syllabus**: admission logistics (fees table, document checklist, other streams' syllabi such
as B.Arch, Civil, Mechanical/Industrial, Applied Science) shown but not recorded.
