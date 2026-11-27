# Avalon Space IOE MSc maths, group g05: Calculus (limits, continuity, derivatives)

- Group: g05
- Classes: Mathematics Class 27 to 36 (channel "Avalon Space", course "IOE MSc Entrance Preparation")
- Topics: calculus (see the per-class sections)
- Source: on-screen whiteboard only (keyframes plus extra frames). Captions not used.
- Videos:
  - Class 27: https://www.youtube.com/watch?v=WoIoybMUnYU
  - Class 28: https://www.youtube.com/watch?v=pf2sKHI25Qo
  - Class 29: https://www.youtube.com/watch?v=rLMQ9RDPo6o
  - Class 30: https://www.youtube.com/watch?v=_IDAfegdKhM
  - Class 31: https://www.youtube.com/watch?v=VHI9MhZ5jzI
  - Class 32: https://www.youtube.com/watch?v=vGY6om2kDh0
  - Class 33: https://www.youtube.com/watch?v=P4rXYr4NljI
  - Class 34: https://www.youtube.com/watch?v=mmXYSDDkp14
  - Class 35: https://www.youtube.com/watch?v=u4vXHyZqYKw
  - Class 36: https://www.youtube.com/watch?v=ZPq88hA3kCE

## Class 27: Calculus overview; limits at a point (LHL/RHL); limits at infinity (https://www.youtube.com/watch?v=WoIoybMUnYU)

**Notes**

Course outline (board, t=02:17-03:19): "Calculus - 12 (Marks)": limit, continuity; derivative, partial derivatives;
indefinite, definite integrals; application of derivatives and definite integrals; ordinary differential equations.

Left- and right-hand limits (t=09:49-11:52):
- On the number line, $x \to a^-$ means $x < a$ with $x$ increasing towards $a$ from the left; $x \to a^+$ means $x > a$ with $x$ decreasing towards $a$ from the right (board writes "$x\downarrow$" under $x\to a^-$ and "$x\uparrow$" next to $x\to a^+$; as arrows of travel these are swapped, the meaning is "approach from left / from right").
- $\lim_{x\to a^+} f(x) = \lim_{x\to a^-} f(x) \iff \lim_{x\to a} f(x) = L$ exists (both one-sided limits equal $L$).
- Used facts: as $x\to 0^+$, $1/x \to +\infty$, $e^{1/x}\to\infty$; as $x\to 0^-$, $1/x\to-\infty$, $e^{1/x}\to e^{-\infty}=0$.

Type 1: limits at infinity of rational functions (t=13:26-18:09):
- Compare the highest powers of numerator and denominator:
  - degree(num) < degree(den): limit $=0$;
  - degree(num) = degree(den): limit = ratio of leading coefficients;
  - degree(num) > degree(den): limit $=\infty$.
- Products of linear factors: $\lim_{x\to\infty}\dfrac{(a_1x+b_1)^{p_1}\cdots}{(c_1x+d_1)^{q_1}\cdots}$ with equal total degree = $\dfrac{a_1^{p_1}\cdots}{c_1^{q_1}\cdots}$ (only the coefficients of $x$ matter).
- Sum of $n$-th powers: the numerator's leading term is (number of terms)$\cdot x^n$.

**Questions**

Q1 [t=06:40] [CLASS] $\lim_{x\to 0}\dfrac{2}{1+e^{1/x}}$
Answer: does not exist (RHL $=0$, LHL $=2$).
Worked: RHL $=\dfrac{2}{1+e^{\infty}}=0$; LHL $=\dfrac{2}{1+e^{-\infty}}=\dfrac{2}{1+0}=2$; RHL $\ne$ LHL.

Q2 [t=13:26] [CLASS] $\lim_{x\to\infty}\dfrac{2x^2+6x+9}{7x^3+2x+5}$
Answer: $0$.
Worked: degree 2 < degree 3.

Q3 [t=13:26] [CLASS] $\lim_{x\to\infty}\dfrac{3x^3+7x^2+5x+2}{7x^3+6x^2+2x+1}$
Answer: $3/7$.
Worked: equal degree; ratio of leading coefficients.

Q4 [t=13:26] [CLASS] $\lim_{x\to\infty}\dfrac{3x^4+6x^2+2x+1}{2x^3+6x^2+1}$
Answer: $\infty$.
Worked: degree 4 > degree 3.

Q5 [t=15:00] [CLASS] $\lim_{x\to\infty}\dfrac{(x+1)^6(x+2)^5}{(x-3)^7(x+5)^4}$
Answer: $1$.
Worked: degrees 11 and 11; $\dfrac{1^6\cdot 1^5}{1^7\cdot 1^4}=1$.

Q6 [t=15:00] [CLASS] $\lim_{x\to\infty}\dfrac{(2x+3)^6(3x+2)^7}{(3x+5)^5(2x+5)^8}$
Answer: $9/4$.
Worked: degrees 13 and 13; $\dfrac{2^6\cdot 3^7}{3^5\cdot 2^8}=\dfrac{3^2}{2^2}=\dfrac94$.

Q7 [t=15:00] [CLASS] $\lim_{x\to\infty}\dfrac{(x+1)^n+(x+2)^n+\dots+(x+100)^n}{(x+1)^n}$
Answer: $100$.
Worked: numerator $=100x^n+\dots$, denominator $=x^n+\dots$, so $100/1=100$.

**Syllabus topic**: 4. Calculus: limits and continuity (plus the calculus syllabus overview).

## Class 28: Limits of sequences and series; L'Hospital's rule (https://www.youtube.com/watch?v=pf2sKHI25Qo)

**Notes**

Limits of $n$-th roots (t=01:24-03:17):
- For $0<x<y$: $\lim_{n\to\infty}(x^n+y^n)^{1/n}=y$ (the larger base).
  Proof shown: $(x^n+y^n)^{1/n}=y\left(1+(x/y)^n\right)^{1/n}\to y\cdot 1$ because $(x/y)^n\to 0$.

Limits of sums of reciprocal products (telescoping, t=02:30-08:44):
- $\dfrac{1}{k(k+1)}=\dfrac1k-\dfrac1{k+1}$; $\dfrac{1}{(2k-1)(2k+1)}=\dfrac12\left(\dfrac1{2k-1}-\dfrac1{2k+1}\right)$.
- Board circles the factors $1\times4$, $4\times7$ (common difference 3) and writes the answer $\tfrac13$ directly.

Type 2: limits using L'Hospital's rule (t=09:48-11:05):
- If $\lim_{x\to a}\dfrac{f(x)}{g(x)}$ is of the form $\dfrac00$ or $\dfrac{\infty}{\infty}$, then $\lim_{x\to a}\dfrac{f(x)}{g(x)}=\lim_{x\to a}\dfrac{f'(x)}{g'(x)}$; if this is again $\dfrac00$ or $\dfrac\infty\infty$, repeat: $=\lim\dfrac{f''(x)}{g''(x)}$, and so on.
- Q9 (starred on the board) shows the check: direct substitution gives $0/(2\theta)$, not an indeterminate form, so the limit is just the value.
- In $\lim_{x\to\theta}$, $\theta$ is a constant; differentiate with respect to $x$ only.
- Form $0\cdot\infty$: rewrite as a quotient of the form $\dfrac00$ or $\dfrac\infty\infty$, then apply L'Hospital (e.g. $x\ln x=\dfrac{\ln x}{1/x}$, $(x-\pi/2)\tan x=\dfrac{x-\pi/2}{\cot x}$).
- $\dfrac{d}{dx}\left(\dfrac1x\right)=\dfrac{d}{dx}x^{-1}=-x^{-2}$; $\dfrac{d}{dx}a^x=a^x\ln a$.
- Standard results: $\lim_{x\to0}\dfrac{a^x-1}{x}=\ln a$; $\lim_{x\to0}\dfrac{a^x-b^x}{c^x-d^x}=\dfrac{\ln(a/b)}{\ln(c/d)}$; $\lim_{x\to1}\dfrac{x+x^2+\dots+x^n-n}{x-1}=1+2+\dots+n=\dfrac{n(n+1)}{2}$.

**Questions**

Q1 [t=01:24] [CLASS] $\lim_{n\to\infty}(3^n+4^n)^{1/n}$
Answer: $4$.
Worked: larger base.

Q2 [t=03:49] [CLASS] $\lim_{n\to\infty}(4^n+5^n)^{1/n}$
Answer: $5$.

Q3 [t=02:30] [CLASS] $\lim_{n\to\infty}\left[\dfrac{1}{1\times2}+\dfrac{1}{2\times3}+\dfrac{1}{3\times4}+\dots+\dfrac{1}{n(n+1)}\right]$
Answer (mine): $1$ (the board shows the telescoping $(1-\tfrac12)+(\tfrac12-\tfrac13)+(\tfrac13-\tfrac14)+\dots$ but the final line is not visible in any frame).
Worked: sum $=1-\dfrac1{n+1}\to1$.

Q4 [t=02:30] [CLASS] $\lim_{n\to\infty}\left[\dfrac{1}{1\times3}+\dfrac{1}{3\times5}+\dots+\dfrac{1}{(2n-1)(2n+1)}\right]$
Answer: $\tfrac12$.
Worked: $=\lim\tfrac12\left[(1-\tfrac13)+(\tfrac13-\tfrac15)+\dots+(\tfrac1{2n-1}-\tfrac1{2n+1})\right]=\lim\tfrac12\left(1-\tfrac1{2n+1}\right)=\tfrac12(1-0)=\tfrac12$.

Q5 [t=07:27] [CLASS] $\lim_{n\to\infty}\left(\dfrac{1}{1\times4}+\dfrac{1}{4\times7}+\dots+\dfrac{1}{(3n-2)(3n+1)}\right)$
Answer: $\tfrac13$.
Worked: $=\tfrac13\left(1-\tfrac1{3n+1}\right)\to\tfrac13$.

Q6 [t=11:47] [CLASS] $\lim_{x\to\theta}\dfrac{x\cos\theta-\theta\cos x}{x-\theta}$
Answer: $\cos\theta+\theta\sin\theta$ (board shows the step $\dfrac{\cos\theta-\theta(-\sin x)}{1-0}$).

Q7 [t=11:47] [CLASS] $\lim_{x\to\theta}\dfrac{x\sin x-\theta\sin\theta}{x-\theta}$
Answer: $\theta\cos\theta+\sin\theta$.
Worked: L'Hospital ($\theta$ constant): $\dfrac{x\cos x+\sin x\cdot1-0}{1-0}$ at $x=\theta$.

Q8 [t=11:47] [CLASS] $\lim_{x\to0}\dfrac{a^x+b^x+c^x-3}{x}$
Answer: $\ln(abc)$.
Worked: $\dfrac00$; $\dfrac{a^x\ln a+b^x\ln b+c^x\ln c-0}{1}\to\ln a+\ln b+\ln c=\ln(abc)$.

Q9 [t=12:15] [CLASS] $\lim_{x\to\theta}\dfrac{x\tan\theta-\theta\tan x}{x+\theta}$
Answer: $0$.
Worked: not an indeterminate form: $\dfrac{0}{2\theta}=0$ (for $\theta\neq0$). Marked with a star on the board (trap question: do not apply L'Hospital).

Q10 [t=14:47] [CLASS] $\lim_{x\to1}\dfrac{x+x^2+x^3+\dots+x^n-n}{x-1}$
Answer: $\dfrac{n(n+1)}{2}$.
Worked: $\dfrac00$; $\dfrac{1+2x+3x^2+\dots+nx^{n-1}-0}{1-0}\to1+2+\dots+n$.

Q11 [t=14:47] [CLASS] For what $n$ is $\lim_{x\to1}\dfrac{x+x^2+x^3+\dots+x^n-n}{x-1}=55$?
Answer: $n=10$.
Worked: $\dfrac{n(n+1)}{2}=55\Rightarrow n(n+1)=110\Rightarrow n=10$ ($n=-11$ rejected).

Q12 [t=14:47] [CLASS] $\lim_{x\to0}\dfrac{a^x-b^x}{c^x-d^x}$
Answer: $\dfrac{\ln(a/b)}{\ln(c/d)}$.
Worked: $\dfrac00$; $\dfrac{a^x\ln a-b^x\ln b}{c^x\ln c-d^x\ln d}\to\dfrac{\ln a-\ln b}{\ln c-\ln d}$.

Q13 [t=14:47] [CLASS] $\lim_{x\to0}\dfrac{a^x-1}{x}$
Answer: $\ln a$.
Worked: $\dfrac{a^x\ln a-0}{1}\to\ln a$.

Q14 [t=19:08] [CLASS] $\lim_{x\to0^+}x\ln x$
Answer: $0$.
Worked: $0\cdot\infty$; $=\lim\dfrac{\ln x}{1/x}$ ($\infty/\infty$) $=\lim\dfrac{1/x}{-1/x^2}=\lim(-x)=0$.

Q15 [t=19:08] [CLASS] $\lim_{x\to\pi/2}(x-\tfrac{\pi}{2})\tan x$
Answer: $-1$.
Worked: $0\cdot\infty$; $=\lim\dfrac{x-\pi/2}{\cot x}$ ($0/0$) $=\lim\dfrac{1-0}{-\csc^2x}=-1$.

Q16 [t=19:08] [CLASS] $\lim_{x\to0^+}x^x$
Answer (mine): $1$. The board only shows a numerical check with $x=0.0001$: "$(0.0001)^{0.0001}=0.$" and is erased before the value is finished [partly illegible / unfinished]. $(0.0001)^{0.0001}=0.99908\ldots$, and $x^x=e^{x\ln x}\to e^0=1$ (using Q14).

**Syllabus topic**: 4. Calculus: limits and continuity (L'Hospital's rule uses ordinary differentiation); 2. Algebra: sequence and series (telescoping sums).

## Class 29: Limits of the form $1^\infty$; one-sided limits with modulus; derivative of an inverse-trig function (https://www.youtube.com/watch?v=rLMQ9RDPo6o)

**Notes**

Standard limits for $e$ (t=01:21-02:30), starred on the board:
- $\lim_{x\to\infty}\left(1+\dfrac1x\right)^x=e$; $\lim_{x\to\infty}\left(1+\dfrac ax\right)^x=e^a$.
- Or: $\lim_{x\to0}(1+x)^{1/x}=e$; $\lim_{x\to0}(1+ax)^{1/x}=e^a$.

Shortcut for $1^\infty$ with linear terms (t=05:00-07:23):
- $\lim_{x\to\infty}\left(1+\dfrac{1}{ax+b}\right)^{cx+d}=e^{c/a}$.
  Derivation shown: $=\lim\left[\left(1+\dfrac1{ax+b}\right)^{ax+b}\right]^{\frac{cx+d}{ax+b}}=e^{\lim\frac{cx+d}{ax+b}}=e^{c/a}$.
- For a quotient: $\lim_{t\to0}\dfrac{(1+t)^{1/t}}{(1+(-1)t)^{1/t}}=\dfrac{e}{e^{-1}}=e^2$ (used with $t=\tan x$, $\cot x=1/\tan x$).

One-sided limits with modulus (t=10:00-11:53): evaluate by substituting a value just to the right or left of the point (e.g. $x=1.5$ for $x\to1^+$, $x=1.9$ for $x\to2^-$), because $|x-a|$ takes a fixed sign on each side.

Change of variable (t=12:30): $\lim_{x\to0}f(x/2)=\lim_{x/2\to0}f(x/2)=\lim_{y\to0}f(y)$.

Inverse-trig substitution (t=13:04-15:02): $\sin^{-1}\left(\dfrac{2x}{1+x^2}\right)=2\tan^{-1}x$ (valid for $|x|\le1$; restriction not stated on board); $\dfrac{d}{dx}\tan^{-1}u=\dfrac{1}{1+u^2}\dfrac{du}{dx}$; $\dfrac{d}{dx}2^x=2^x\ln2$.

**Questions**

Q1 [t=03:49] [CLASS] $\lim_{n\to\infty}\left(\dfrac{n+2}{n}\right)^n$
Answer: $e^2$.
Worked: $=\lim\left(1+\dfrac2n\right)^n=e^2$.

Q2 [t=03:49] [CLASS] $\lim_{h\to0}(1+3h)^{1/h}$
Answer: $e^3$.

Q3 [t=05:00] [CLASS] $\lim_{x\to\infty}\left(1+\dfrac{1}{2x+3}\right)^{4x+5}$
Answer: $e^2$.
Worked: $=\lim\left[\left(1+\dfrac1{2x+3}\right)^{2x+3}\right]^{\frac{4x+5}{2x+3}}=e^{\lim\frac{4x+5}{2x+3}}=e^2$.

Q4 [t=07:23] [CLASS] $\lim_{x\to0}\left(\dfrac{1+\tan x}{1-\tan x}\right)^{\cot x}$
Answer: $e^2$.
Worked: $=\lim_{\tan x\to0}\dfrac{(1+\tan x)^{1/\tan x}}{(1+(-1)\tan x)^{1/\tan x}}=\dfrac{e}{e^{-1}}=e^2$.

Q5 [t=07:23] [CLASS] $\lim_{x\to0}\left(\dfrac{1-\sin x}{1+\sin x}\right)^{\operatorname{cosec}x}$
Answer: $e^{-2}$.
Worked: $=\dfrac{e^{-1}}{e}=e^{-2}$.

Q6 [t=10:00] [CLASS] $\lim_{x\to0}\dfrac{|x|}{x}$
Answer (mine): does not exist (RHL $=1$, LHL $=-1$). Board shows RHL $\lim_{x\to0^+}\frac{|x|}{x}=\frac{|0.1|}{0.1}=1$; the LHL line is hidden by the teacher [partly illegible].

Q7 [t=10:00] [CLASS] $\lim_{x\to1^+}\dfrac{|x-1|}{1-x}$
Answer: $-1$.
Worked: put $x=1.5$: $\dfrac{|1.5-1|}{1-1.5}=\dfrac{0.5}{-0.5}=-1$.

Q8 [t=10:00] [CLASS] $\lim_{x\to2^-}\dfrac{|2-x|}{2-x}$
Answer: $1$.
Worked: put $x=1.9$: $\dfrac{|2-1.9|}{2-1.9}=\dfrac{0.1}{0.1}=1$.

Q9 [t=12:30] [CLASS] If $\lim_{x\to0}f(x)=a^2$, then $\lim_{x\to0}f(x/2)=$?
Answer: $a^2$.
Worked: let $y=x/2$; $y\to0$; $\lim_{y\to0}f(y)=a^2$.

Q10 [t=13:04] [CLASS] $f(x)=\sin^{-1}\left(\dfrac{2^{x+1}}{1+4^x}\right)$; find $f'(x)$.
Answer: $f'(x)=\dfrac{2}{1+(2^x)^2}\cdot2^x\ln2=\dfrac{2^{x+1}\ln2}{1+4^x}$.
Worked: $\dfrac{2\cdot2^x}{1+(2^x)^2}$, so $f(x)=2\tan^{-1}(2^x)$; chain rule.
Note (mine): the identity needs $2^x\le1$, i.e. $x\le0$. For $x>0$, $f(x)=\pi-2\tan^{-1}(2^x)$ and $f'(x)=-\dfrac{2^{x+1}\ln2}{1+4^x}$ (checked numerically with sympy). The board answer is the standard MCQ key and is right for $x<0$.

**Syllabus topic**: 4. Calculus: limits and continuity; ordinary differentiation (inverse-trig derivative).

## Class 30: Continuity; points of discontinuity; derivative from first principles and basic derivatives (https://www.youtube.com/watch?v=_IDAfegdKhM)

**Notes**

Continuity of a function (t=00:30-02:30):
- $f(x)$ is continuous at $x=a$ if $\lim_{x\to a}f(x)=f(a)$, i.e. $\lim_{x\to a^+}f(x)=\lim_{x\to a^-}f(x)=f(a)$.
- For a function defined as $g(x)$ for $x\ne a$ and $\lambda$ at $x=a$: continuity needs $\lambda=\lim_{x\to a}g(x)$.
- For a piecewise function: equate $f(a)$ with the one-sided limit from the other piece.

Points of discontinuity (t=10:00-20:00):
- $\sin x$: no point of discontinuity.
- Rational function: discontinuous where the denominator is $0$ (e.g. $\dfrac{x+2}{x-1}$: $x=1$). If the denominator is never $0$ (e.g. $\dfrac{1}{x^2+1}$, or $x^2+7|x|+12>0$) there is none.
- With $|x|$ in a quadratic: $x^2-5|x|+6=0\Rightarrow|x|=2,3\Rightarrow x=\pm2,\pm3$.
- $\operatorname{cosec}x=\dfrac1{\sin x}$: $\sin x=0\Rightarrow x=0,\pm\pi,\pm2\pi,\dots$, i.e. $x=n\pi$, $n\in\mathbb Z$.
- $\sec x=\dfrac1{\cos x}$: $\cos x=0\Rightarrow x=\pm\frac\pi2,\pm\frac{3\pi}2,\dots$, i.e. $x=(2n+1)\frac\pi2$ or $x=(2n-1)\frac\pi2$, $n\in\mathbb Z$.
- $|x|+1$: no point of discontinuity.
- Greatest integer function $[x]$ (step graph drawn): discontinuous at every integer, $x=n$, $n\in\mathbb Z$ ($x=0,\pm1,\pm2,\dots$).

Derivative (differential coefficient) (t=22:00-27:29):
- First principle: $f'(x)=\lim_{h\to0}\dfrac{f(x+h)-f(x)}{h}$.
- Basic derivatives:
  1. $\dfrac{d}{dx}x^n=nx^{n-1}$, $n\in\mathbb R$.
  2. $\dfrac{d}{dx}[f(x)]^n=n[f(x)]^{n-1}f'(x)$ (chain factor not visible in the frame; standard form).
  3. $\dfrac{d}{da}a^x=xa^{x-1}$ (differentiating w.r.t. $a$); $\dfrac{d}{dx}a^x=a^x\ln a$; $\dfrac{d}{dx}e^a=0$; $\dfrac{d}{dx}e^{ax}=ae^{ax}$.
  4. $\dfrac{d}{dx}\log_e a=0$; $\dfrac{d}{dx}\ln x=\dfrac1x$ ($x>0$); $\dfrac{d}{dx}\ln|x|=\dfrac1x$ ($x\ne0$); $\dfrac{d}{dx}\log_a x=\dfrac{1}{x\ln a}$ ($x>0$).

**Questions**

Q1 [t=02:30] [CLASS] $f(x)=\dfrac{2^x-1}{3^x-1}$ for $x\ne0$, $f(x)=\lambda$ for $x=0$. For what $\lambda$ is $f$ continuous at $x=0$?
Answer: $\lambda=\dfrac{\ln2}{\ln3}$.
Worked: $\lambda=\lim_{x\to0}\dfrac{2^x-1}{3^x-1}$ $(0/0)$ $=\lim\dfrac{2^x\ln2-0}{3^x\ln3-0}=\dfrac{\ln2}{\ln3}$.

Q2 [t=05:00] [CLASS] $f(x)=x^2+5x+2$ for $x\le1$, $f(x)=ax+5$ for $x>1$. For what $a$ is $f$ continuous at $x=1$?
Answer: $a=3$.
Worked: $f(1)=1+5+2=8$; $\lim_{x\to1^+}(ax+5)=a+5$; $8=a+5\Rightarrow a=3$.

Q3 [t=07:30] [CLASS] $f(x)=(x-\frac\pi2)\tan x$ for $x\ne\frac\pi2$, $f(x)=\lambda$ for $x=\frac\pi2$. For what $\lambda$ is $f$ continuous at $x=\frac\pi2$?
Answer: $\lambda=-1$.
Worked: $0\cdot\infty$; $=\lim\dfrac{x-\pi/2}{\cot x}=\dfrac{1}{-\csc^2x}\Big|_{\pi/2}=-1$.

Q4 [t=10:30] [CLASS] Points of discontinuity of $f(x)=\dfrac{1}{x^2+1}$.
Answer (mine): none ($x^2+1>0$). The board answer is not visible.

Q5 [t=11:30] [CLASS] Points of discontinuity of $f(x)=\dfrac{x-2}{x^2-5x+6}$.
Answer: $x=2,3$.
Worked: $\dfrac{x-2}{(x-2)(x-3)}$; $f(3)=\infty$, $f(2)=0/0$ (undefined), so both $2$ and $3$.

Q6 [t=11:30] [CLASS] Points of discontinuity of $f(x)=\dfrac{1}{x(x+1)(x+2)}$.
Answer: $x=0,-1,-2$.

Q7 [t=11:30] [CLASS] Points of discontinuity of $f(x)=\dfrac{x+1}{x^2-5|x|+6}$.
Answer: $x=\pm2,\pm3$.
Worked: $|x|=2,3$.

Q8 [t=11:30] [CLASS] Points of discontinuity of $f(x)=\dfrac{x+5}{x^2+7|x|+12}$.
Answer: none ("No": every term of the denominator is $\ge0$ and $12>0$).

Q9 [t=11:30] [CLASS] Points of discontinuity of $f(x)=\operatorname{cosec}x$.
Answer: $x=n\pi$, $n\in\mathbb Z$.

Q10 [t=11:30] [CLASS] Points of discontinuity of $f(x)=\sec x$.
Answer: $x=(2n+1)\frac\pi2$, $n\in\mathbb Z$.

Q11 [t=11:30] [CLASS] Points of discontinuity of $f(x)=|x|+1$.
Answer: none.

Q12 [t=11:30] [CLASS] Points of discontinuity of $f(x)=[x]$.
Answer: $x=n$, $n\in\mathbb Z$.

**Syllabus topic**: 4. Calculus: limits and continuity; ordinary differentiation (definition and standard derivatives).


## Class 31: Derivatives of inverse trigonometric functions; substitution tricks (https://www.youtube.com/watch?v=VHI9MhZ5jzI)

**Notes**

*Derivatives of inverse trigonometric functions* (board title "Derivative of Trigonometric functions", item 1)
- $\dfrac{d}{dx}\sin^{-1}x=\dfrac{1}{\sqrt{1-x^2}}$, $\dfrac{d}{dx}\cos^{-1}x=-\dfrac{1}{\sqrt{1-x^2}}$
- $\dfrac{d}{dx}\tan^{-1}x=\dfrac{1}{1+x^2}$, $\dfrac{d}{dx}\cot^{-1}x=-\dfrac{1}{1+x^2}$
- $\dfrac{d}{dx}\sec^{-1}x=\dfrac{1}{x\sqrt{x^2-1}}$, $\dfrac{d}{dx}\operatorname{cosec}^{-1}x=-\dfrac{1}{x\sqrt{x^2-1}}$

*Equivalent forms to recognise before differentiating* (items 2 to 7)
- (2) $y=\dfrac{1+\tan x}{1-\tan x}=\dfrac{\cos x+\sin x}{\cos x-\sin x}=\sqrt{\dfrac{1+\sin 2x}{1-\sin 2x}}=\dfrac{1+\sin 2x}{\cos 2x}$ $\big(=\tan(\tfrac\pi4+x)\big)$.
- (3) $\tan x=\dfrac{\sin x}{\cos x}=\sqrt{\dfrac{1-\cos 2x}{1+\cos 2x}}=\dfrac{\sin 2x}{1+\cos 2x}$.
- (4) $2\tan^{-1}x=\sin^{-1}\dfrac{2x}{1+x^2}=\cos^{-1}\dfrac{1-x^2}{1+x^2}=\tan^{-1}\dfrac{2x}{1-x^2}$.
- (5) $\sin^{-1}x+\cos^{-1}x=\frac\pi2$; $\tan^{-1}x+\cot^{-1}x=\frac\pi2$ (corrected: board wrote $\tan^{-1}x+\cos^{-1}x$); $\sec^{-1}x+\operatorname{cosec}^{-1}x=\frac\pi2$.
- (6) $\sin^{-1}x\pm\sin^{-1}y=\sin^{-1}\!\big(x\sqrt{1-y^2}\pm y\sqrt{1-x^2}\big)$;
  $\cos^{-1}x\pm\cos^{-1}y=\cos^{-1}\!\big(xy\mp\sqrt{1-x^2}\sqrt{1-y^2}\big)$;
  $\tan^{-1}x+\tan^{-1}y=\tan^{-1}\dfrac{x+y}{1-xy}$ if $xy<1$, $=\pi+\tan^{-1}\dfrac{x+y}{1-xy}$ if $xy>1$ (this second case needs $x,y>0$).
- (7) Reciprocal forms: $\sin^{-1}x=\operatorname{cosec}^{-1}\frac1x$, $\sec^{-1}x=\cos^{-1}\frac1x$, $\tan^{-1}x=\cot^{-1}\frac1x$, etc.
- Triangle trick: let $A=\sin^{-1}x$, so $\sin A=x/1$; right triangle with opposite $x$, hypotenuse $1$, adjacent $\sqrt{1-x^2}$. Then
  $\sin^{-1}x=\tan^{-1}\dfrac{x}{\sqrt{1-x^2}}=\cot^{-1}\dfrac{\sqrt{1-x^2}}{x}=\sec^{-1}\dfrac{1}{\sqrt{1-x^2}}$.
- Method: simplify the inverse-trig expression to $\sin^{-1}(\sin u)=u$, $2\tan^{-1}x$, $\tan^{-1}a\pm\tan^{-1}x$ or a constant, then differentiate.
- Shortcut for $\tan^{-1}\dfrac{a\cos x\pm b\sin x}{b\cos x\mp a\sin x}$: divide numerator and denominator by $b\cos x$ to get $\tan^{-1}\frac ab\pm x$.
- Shortcut for $\tan^{-1}\dfrac{p+qx}{q-px}$: divide by $q$ to get $\tan^{-1}\frac pq+\tan^{-1}x$, so the derivative is $\frac{1}{1+x^2}$.

**Questions**

Q1 [t=11:55] [CLASS] Find $\dfrac{dy}{dx}$ for $y=\sin^{-1}\dfrac{1-x^2}{1+x^2}$.
Answer: $\dfrac{-2}{1+x^2}$.
Worked: $y=\frac\pi2-\cos^{-1}\frac{1-x^2}{1+x^2}=\frac\pi2-2\tan^{-1}x$ (for $x>0$).

Q2 [t=11:55] [CLASS] Find $\dfrac{dy}{dx}$ for $y=\sin^{-1}(\cos x)+\cos^{-1}(\sin x)$.
Answer: $-2$.
Worked: $y=\sin^{-1}(\sin(\frac\pi2-x))+\cos^{-1}(\cos(\frac\pi2-x))=\frac\pi2-x+\frac\pi2-x$.

Q3 [t=11:55] [CLASS] Find $\dfrac{dy}{dx}$ for $y=2\tan^{-1}\sqrt{\dfrac{1-\cos 2x}{1+\cos 2x}}$.
Answer: $2$.
Worked: $\sqrt{\frac{1-\cos2x}{1+\cos2x}}=\tan x$, so $y=2\tan^{-1}(\tan x)=2x$.

Q4 [t=11:55] [CLASS] Find $\dfrac{dy}{dx}$ for $y=2\tan^{-1}\dfrac{1-\tan(x/2)}{1+\tan(x/2)}$.
Answer (mine): $-1$ (the board's last line is hidden by the hand; the step before it is visible).
Worked: $y=2\tan^{-1}\big(\tan(\frac\pi4-\frac x2)\big)=2(\frac\pi4-\frac x2)=\frac\pi2-x$.

Q5 [t=16:25] [CLASS] Find $\dfrac{dy}{dx}$ for $y=\sin^{-1}\big(\sqrt{a-ax}+\sqrt{x-ax}\big)$.
Answer: $\dfrac{1}{\sqrt{1-x}}\cdot\dfrac{1}{2\sqrt x}=\dfrac{1}{2\sqrt{x(1-x)}}$.
Worked: $y=\sin^{-1}\big(\sqrt a\sqrt{1-(\sqrt x)^2}+\sqrt x\sqrt{1-(\sqrt a)^2}\big)=\sin^{-1}\sqrt a+\sin^{-1}\sqrt x$; the first term is constant.

Q6 [t=16:25] [CLASS] Find $\dfrac{dy}{dx}$ for $y=\sin^{-1}\sqrt{\dfrac{1-x}{1+x}}+\sec^{-1}\sqrt{\dfrac{1+x}{1-x}}$.
Answer: $0$.
Worked: $\sec^{-1}\sqrt{\frac{1+x}{1-x}}=\cos^{-1}\sqrt{\frac{1-x}{1+x}}$, so $y=\frac\pi2$.

Q7 [t=16:25] [CLASS] Find $\dfrac{dy}{dx}$ for $y=\sec^{-1}\dfrac{1+x^2}{1-x^2}-\cot^{-1}\dfrac{1-x^2}{2x}$.
Answer: $0$.
Worked: $y=\cos^{-1}\frac{1-x^2}{1+x^2}-\tan^{-1}\frac{2x}{1-x^2}=2\tan^{-1}x-2\tan^{-1}x=0$.

Q8 [t=21:50] [CLASS] Find $\dfrac{dy}{dx}$ for $y=\tan^{-1}\dfrac{2+3x}{3-2x}$.
Answer: $\dfrac{1}{1+x^2}$.
Worked: divide by 3: $\tan^{-1}\dfrac{\frac23+x}{1-\frac23x}=\tan^{-1}\frac23+\tan^{-1}x$.

Q9 [t=21:50] [CLASS] Find $\dfrac{dy}{dx}$ for $y=\tan^{-1}\dfrac{1+2x}{2-x}$.
Answer: $\dfrac{1}{1+x^2}$.
Worked: $\tan^{-1}\dfrac{\frac12+x}{1-\frac12x}=\tan^{-1}\frac12+\tan^{-1}x$.

Q10 [t=21:50] [CLASS] Find $\dfrac{dy}{dx}$ for $y=\tan^{-1}\dfrac{2x}{1+3x^2}+\tan^{-1}x$.
Answer: $\dfrac{3}{1+9x^2}$.
Worked: $\frac{2x}{1+3x^2}=\frac{3x-x}{1+3x\cdot x}$, so $y=\tan^{-1}3x-\tan^{-1}x+\tan^{-1}x=\tan^{-1}3x$.

Q11 [t=21:50] [CLASS] Find $\dfrac{dy}{dx}$ at $x=e$ for $y=\cos^{-1}\dfrac{1-(\ln x)^2}{1+(\ln x)^2}$.
Answer (mine): $\dfrac1e$ (the board shows $y=2\tan^{-1}(\ln x)$; the final line was not captured).
Worked: $y'=\dfrac{2}{x(1+\ln^2x)}$; at $x=e$: $\frac{2}{2e}$.

Q12 [t=25:40] [CLASS] Find $\dfrac{dy}{dx}$ at $x=e$ for $y=\tan^{-1}\dfrac{1-\ln x^2}{1+\ln x^2}+\tan^{-1}\dfrac{2\ln x+3}{1-6\ln x}$.
Answer: $0$.
Worked: $y=\tan^{-1}1-\tan^{-1}(\ln x^2)+\tan^{-1}3+\tan^{-1}(2\ln x)$, and $\ln x^2=2\ln x$, so $y$ is constant.

Q13 [t=27:00] [CLASS] Find $\dfrac{dy}{dx}$ for $y=\tan^{-1}\dfrac{a\cos x-b\sin x}{b\cos x+a\sin x}$.
Answer: $-1$.
Worked: divide by $b\cos x$: $y=\tan^{-1}\frac ab-\tan^{-1}(\tan x)$.

Q14 [t=27:40] [CLASS] Find $\dfrac{dy}{dx}$ for $y=\tan^{-1}\dfrac{a\cos x+b\sin x}{b\cos x-a\sin x}$.
Answer: $1$.
Worked: $y=\tan^{-1}\dfrac{\frac ab+\tan x}{1-\frac ab\tan x}=\tan^{-1}\frac ab+x$, so $y'=0+1$.

All answers checked numerically with sympy.

**Syllabus topic**: 4. Calculus: ordinary differentiation (derivatives of inverse trigonometric functions); uses trigonometric and inverse-trigonometric identities.

## Class 32: Implicit differentiation (https://www.youtube.com/watch?v=vGY6om2kDh0)

Recorded from a Zoom session (board filmed by webcam); the camera drops out for a few seconds at about 0:55 and 9:15.

**Notes**

*Implicit differentiation, partial-derivative method* (used in every example)
- For $f(x,y)=c$: $\dfrac{dy}{dx}=-\dfrac{\partial f/\partial x}{\partial f/\partial y}$. The board writes each term's partial derivative in the numerator and denominator, with $0$ for terms that do not contain that variable.
- Move everything to one side first, e.g. $2^x+2^y=2^{x+y}$ becomes $2^x+2^y-2^x\cdot2^y=0$.
- Alternative for exponential forms: divide by $2^{x+y}$ to get $2^{-y}+2^{-x}=1$, then differentiate.

*Fact (shortcut)*
- If $x^m\,y^n=(x+y)^{m+n}$, then $\dfrac{dy}{dx}=\dfrac yx$.
  Examples: $(x+y)^7=x^3y^4$ and $x^3y^6=(x+y)^9$ both give $\dfrac{dy}{dx}=\dfrac yx$.

**Questions**

Q1 [t=00:50] [CLASS] Find $\dfrac{dy}{dx}$ for $ax^2+2hxy+by^2=c$.
Answer: $\dfrac{dy}{dx}=-\dfrac{ax+hy}{hx+by}$.
Worked: $-\dfrac{2ax+2hy+0}{0+2hx+2by}$.

Q2 [t=00:50] [CLASS] Find $\dfrac{dy}{dx}$ for $\sin(x^2+y^2)+\cos(x^2-y^2)=c$.
Answer (mine): $\dfrac{dy}{dx}=-\dfrac{x\,[\cos(x^2+y^2)-\sin(x^2-y^2)]}{y\,[\cos(x^2+y^2)+\sin(x^2-y^2)]}$.
Worked: listed at 0:50 and taken up at the end (22:20, written with $=0$): numerator $\cos(x^2+y^2)\cdot2x-\sin(x^2-y^2)\cdot2x$, denominator $\cos(x^2+y^2)\cdot2y-\sin(x^2-y^2)\cdot(-2y)$. The recording ends while the denominator is being written, so the final line is not shown.

Q3 [t=04:50] [CLASS] $\dfrac{dy}{dx}$ of $2^x+2^y=2^{x+y}$ is: a) $2^{y-x}$ b) $2^{x-y}$ c) $-2^{y-x}$ d) $-2^{x-y}$
Answer: c) $-2^{y-x}$.
Worked: $f=2^x+2^y-2^x2^y$; $\dfrac{dy}{dx}=-\dfrac{2^x\ln2-2^y2^x\ln2}{2^y\ln2-2^x2^y\ln2}=-\dfrac{2^x-(2^x+2^y)}{2^y-(2^x+2^y)}=-2^{y-x}$. Or: $2^{-y}+2^{-x}=1$, so $\dfrac{dy}{dx}=-\dfrac{-2^{-x}\ln2}{-2^{-y}\ln2}=-2^{y-x}$.

Q4 [t=10:35] [CLASS] Find $\dfrac{dy}{dx}$ for $ax^3+3bx^2y+3kxy^2+by^3=c$ (the first term is hidden by the teacher's arm in the list; $ax^3$ is read from the worked $3ax^2$).
Answer: $\dfrac{dy}{dx}=-\dfrac{3ax^2+6bxy+3ky^2}{3bx^2+6kxy+3by^2}=-\dfrac{ax^2+2bxy+ky^2}{bx^2+2kxy+by^2}$.

Q5 [t=10:35] [CLASS] Find $\dfrac{dy}{dx}$ for $xy+2x^2y^2+3x^3y^3=c$.
Answer: $-\dfrac yx$.
Worked: $-\dfrac{y+4xy^2+9x^2y^3}{x+4x^2y+9x^3y^2}=-\dfrac{y(1+4xy+9x^2y^2)}{x(1+4xy+9x^2y^2)}$.

Q6 [t=10:35] [CLASS] Find $\dfrac{dy}{dx}$ for $\cos(x+y)+\sin(x+y)=c$.
Answer: $-1$.
Worked: numerator and denominator are the same expression $-\sin(x+y)+\cos(x+y)$, with factors $(1+0)$ and $(0+1)$.

Q7 [t=10:35] [CLASS] Find $\dfrac{dy}{dx}$ for $3\cos(xy)+4\sin(xy)=5$.
Answer: $-\dfrac yx$.
Worked: $-\dfrac{-3\sin(xy)\,y+4\cos(xy)\,y}{-3\sin(xy)\,x+4\cos(xy)\,x}=-\dfrac yx$.

Q8 [t=16:55] [CLASS] Find $\dfrac{dy}{dx}$ for $(x+y)^7-x^3y^4=0$.
Answer: $\dfrac yx$.
Worked: $(x+y)^7=x^3y^4$ has the form $x^my^n=(x+y)^{m+n}$ with $3+4=7$.

Q9 [t=18:00] [CLASS] $x^3y^6=(x+y)^9$: find $\dfrac{dy}{dx}$.
Answer: $\dfrac yx$ (same fact, $3+6=9$).

All answers checked with sympy (Q3, Q8, Q9 checked on points of the curve).

**Syllabus topic**: 4. Calculus: ordinary and partial differentiation (implicit functions via partial derivatives).

## Class 33: Partial derivatives; homogeneous functions; Euler's theorem (https://www.youtube.com/watch?v=P4rXYr4NljI)

Recorded from a Zoom session with a digital whiteboard (screen share).

**Notes**

*Partial derivatives*
- $\dfrac{\partial u}{\partial x}=\lim_{\Delta x\to0}\dfrac{u(x+\Delta x,y)-u(x,y)}{\Delta x}$ (partial derivative of $u(x,y)$ with respect to $x$).
- $\dfrac{\partial u}{\partial y}=\lim_{\Delta y\to0}\dfrac{u(x,y+\Delta y)-u(x,y)}{\Delta y}$.
- Treat the other variable as a constant. Example: $u=3xy^2+6x^2y+5$: $\dfrac{\partial u}{\partial x}=3y^2\cdot1+6y\cdot2x+0=3y^2+12xy$; $\dfrac{\partial u}{\partial y}=6xy+6x^2\cdot1+0=6xy+6x^2$.

*Homogeneous functions*
- $f$ is homogeneous of degree $n$ if $f(tx,ty)=t^nf(x,y)$.
- Example: $f=x^2y+xy^2$: $f(tx,ty)=(tx)^2(ty)+(tx)(ty)^2=t^3(x^2y+xy^2)=t^3f(x,y)$, so $f$ is homogeneous of degree 3 (corrected: board says "degree $n$").
- $f=xy+x^2y$ is not homogeneous (its terms have different degrees, 2 and 3).
- $f=\dfrac{x^2y+y^3}{x^2+y^2}$ is homogeneous of degree $3-2=1$ (numerator degree minus denominator degree).

*Euler's theorem*
- If $u=f(x,y)$ is homogeneous of degree $n$, then $x\dfrac{\partial u}{\partial x}+y\dfrac{\partial u}{\partial y}=n\,u$.
- Trick when $u$ itself is not homogeneous but $g(u)$ is homogeneous of degree $n$: $x\dfrac{\partial u}{\partial x}+y\dfrac{\partial u}{\partial y}=n\dfrac{g(u)}{g'(u)}$. Example: if $\sin u$ is homogeneous of degree 1, the result is $\dfrac{\sin u}{\cos u}=\tan u$.

**Questions**

Q1 [t=15:20] [CLASS] Let $u=x^2y+y^3+x^3$. Find $x\dfrac{\partial u}{\partial x}+y\dfrac{\partial u}{\partial y}$.
Answer: $3u=3(x^2y+x^3+y^3)$.

Q2 [t=15:20] [CLASS] $u=\dfrac{\sqrt x+\sqrt y}{x+y}$. Find $x\dfrac{\partial u}{\partial x}+y\dfrac{\partial u}{\partial y}$.
Answer: $-\tfrac12u$.
Worked: degree $\tfrac12-1=-\tfrac12$.

Q3 [t=15:20] [CLASS] $u=\sin(x/y)+\cos(y/x)$. Find $x\dfrac{\partial u}{\partial x}+y\dfrac{\partial u}{\partial y}$.
Answer: $0\cdot u=0$ (degree 0).

Q4 [t=15:20] [CLASS] $u=\dfrac{x^3+y^3}{x-y}$. Find $x\dfrac{\partial u}{\partial x}+y\dfrac{\partial u}{\partial y}$.
Answer: $2u$ (degree $3-1=2$).

Q5 [t=15:20] [CLASS] (starred) $u=\sin^{-1}\dfrac{x^2+y^2}{x+y}$. Find $x\dfrac{\partial u}{\partial x}+y\dfrac{\partial u}{\partial y}$.
Answer: $\tan u$.
Worked: $u$ is not homogeneous, but $\sin u=\dfrac{x^2+y^2}{x+y}$ is homogeneous of degree 1, so $x\dfrac{\partial(\sin u)}{\partial x}+y\dfrac{\partial(\sin u)}{\partial y}=\sin u$, i.e. $\cos u\big(xu_x+yu_y\big)=\sin u$.

All answers checked with sympy.

**Syllabus topic**: 4. Calculus: partial differentiation (homogeneous functions, Euler's theorem).

## Class 34: Antiderivatives; standard integrals; simple integration (https://www.youtube.com/watch?v=mmXYSDDkp14)

**Notes**

*Definition*
- Let $f(x)$ be a given function and $F(x)$ be such that $\dfrac{dF(x)}{dx}=f(x)$. Then $F(x)$ is an antiderivative of $f(x)$ and we write $\int f(x)\,dx=F(x)+C$.

*Basic antiderivatives* (board numbering)
1. $\int x^n\,dx=\dfrac{x^{n+1}}{n+1}+C$ $(n\ne-1)$
2. $\int\frac1x\,dx=\ln x+C$
3. $\int(ax+b)^n\,dx=\dfrac{(ax+b)^{n+1}}{a(n+1)}+C$
4. $\int\dfrac{dx}{ax+b}=\dfrac{\ln(ax+b)}{a}+C$
5. $\int e^{ax}\,dx=\dfrac{e^{ax}}{a}+C$
6. $\int a^x\,dx=\dfrac{a^x}{\ln a}+C$
7. $\int\sin x\,dx=-\cos x+C$
8. $\int\cos x\,dx=\sin x+C$
9. $\int\sec^2x\,dx=\tan x+C$
10. $\int\operatorname{cosec}x\cot x\,dx=-\operatorname{cosec}x+C$
11. $\int\operatorname{cosec}^2x\,dx=-\cot x+C$
12. $\int\sec x\tan x\,dx=\sec x+C$
13. $\int\dfrac{dx}{x^2+a^2}=\dfrac1a\tan^{-1}\dfrac xa+C$
14. $\int\dfrac{dx}{a^2-x^2}=\dfrac1{2a}\ln\dfrac{a+x}{a-x}+C$
15. $\int\dfrac{dx}{x^2-a^2}=\dfrac1{2a}\ln\dfrac{x-a}{x+a}+C$ (right side partly hidden by the hand; standard result)
16. $\int\dfrac{dx}{\sqrt{a^2-x^2}}=\sin^{-1}\dfrac xa+C$
17. $\int\dfrac{dx}{x\sqrt{x^2-a^2}}=\dfrac1a\sec^{-1}\dfrac xa+C$ (partly hidden; the visible part ends in "$^{-1}(x/a)+C$")
18. $\int\dfrac{dx}{\sqrt{x^2+a^2}}=\ln\big(x+\sqrt{x^2+a^2}\big)+C$
19. $\int\dfrac{dx}{\sqrt{x^2-a^2}}=\ln\big(x+\sqrt{x^2-a^2}\big)+C$
20. $\int\sqrt{x^2+a^2}\,dx=\dfrac x2\sqrt{x^2+a^2}+\dfrac{a^2}2\ln\big(x+\sqrt{x^2+a^2}\big)+C$
21. $\int\sqrt{x^2-a^2}\,dx=\dfrac x2\sqrt{x^2-a^2}-\dfrac{a^2}2\ln\big(x+\sqrt{x^2-a^2}\big)+C$
22. $\int\sqrt{a^2-x^2}\,dx=\dfrac x2\sqrt{a^2-x^2}+\dfrac{a^2}2\sin^{-1}\dfrac xa+C$
23. $\int e^{ax}\cos bx\,dx=\dfrac{e^{ax}}{a^2+b^2}(a\cos bx+b\sin bx)+C$
24. $\int e^{ax}\sin bx\,dx=\dfrac{e^{ax}}{a^2+b^2}(a\sin bx-b\cos bx)+C$

*Integration by parts*
- $\int u\,v\,dx=u\int v\,dx-\int\Big(\dfrac{du}{dx}\int v\,dx\Big)dx$.

*Useful identities used*
- $\sin^2x=\dfrac{1-\cos2x}2$; $\sin3\theta=3\sin\theta-4\sin^3\theta$; $\cos3\theta=4\cos^3\theta-3\cos\theta$, so $\cos^3x=\dfrac{\cos3x+3\cos x}4$.
- $\tan^2x=\sec^2x-1$; $\cot^2x=\operatorname{cosec}^2x-1$; $\sin^{-1}x+\cos^{-1}x=\frac\pi2$; $\sin^{-1}(\cos x)=\sin^{-1}(\sin(\frac\pi2-x))=\frac\pi2-x$.

*Log rule*
- $\int\dfrac{f'(x)}{f(x)}\,dx=\ln f(x)+C$.
- $\int\tan x\,dx=-\int\frac{-\sin x}{\cos x}dx=-\ln\cos x=\ln\sec x+C$; $\int\cot x\,dx=\ln\sin x+C$.
- $\int\sec x\,dx=\int\dfrac{\sec x(\sec x+\tan x)}{\sec x+\tan x}dx=\ln(\sec x+\tan x)+C$.
- $\int\operatorname{cosec}x\,dx=\int\dfrac{\operatorname{cosec}x(\operatorname{cosec}x-\cot x)}{\operatorname{cosec}x-\cot x}dx=\ln(\operatorname{cosec}x-\cot x)+C$.

**Questions**

Q1 [t=14:10] [CLASS] $\int\sin^2x\,dx$.
Answer: $\frac12\big(x-\frac{\sin2x}2\big)+C$.

Q2 [t=14:10] [CLASS] $\int\cos^3x\,dx$.
Answer: $\frac14\big(\frac{\sin3x}3+3\sin x\big)+C$.
Worked: $\cos^3x=\frac{\cos3x+3\cos x}4$ (the teacher first wrote $\cos3x-3\cos x$, then corrected the sign on the board).

Q3 [t=14:10] [CLASS] $\int\sin^{-1}x\,dx+\int\cos^{-1}x\,dx$.
Answer: $\int\frac\pi2\,dx=\frac{\pi x}2+C$.

Q4 [t=14:10] [CLASS] $\int\sin^{-1}(\cos x)\,dx$.
Answer: $\frac{\pi x}2-\frac{x^2}2+C$.

Q5 [t=14:10] [CLASS] $\int\tan^2x\,dx$.
Answer: $\tan x-x+C$.

Q6 [t=14:10] [CLASS] $\int\cot^2x\,dx$.
Answer: $-\cot x-x+C$.

Q7 [t=14:10] [CLASS] $\int3^xe^x\,dx$.
Answer (mine): $\dfrac{(3e)^x}{\ln(3e)}+C=\dfrac{(3e)^x}{1+\ln3}+C$. The board shows the step $\int(3e)^x\,dx$; the last line was not captured.

Q8 [t=14:10] [CLASS] $\int\sin^2\theta\,d\theta-\int\cos^2\theta\,d\theta$.
Answer: $-\int\cos2\theta\,d\theta=-\dfrac{\sin2\theta}2+C$.

Q9 [t=20:35] [CLASS] $\int\dfrac{dx}{\sqrt{x^2-9}}$.
Answer: $\ln\big(x+\sqrt{x^2-9}\big)+C$.

Q10 [t=20:35] [CLASS] $\int\dfrac{dx}{9+x^2}$.
Answer: $\int\dfrac{dx}{3^2+x^2}=\frac13\tan^{-1}\frac x3+C$.

Q11 [t=20:35] [CLASS] $\int\dfrac{dx}{x\sqrt{x^2-4}}$ [partly illegible: the constant under the root looks like 4; the board answer uses 2].
Answer: $\frac12\sec^{-1}\frac x2+C$.

Q12 [t=22:40] [CLASS] $\int\tan x\,dx$. Answer: $-\ln\cos x=\ln\sec x+C$.

Q13 [t=22:40] [CLASS] $\int\cot x\,dx$. Answer: $\ln\sin x+C$.

Q14 [t=22:40] [CLASS] $\int\operatorname{cosec}x\,dx$. Answer: $\ln(\operatorname{cosec}x-\cot x)+C$.

Q15 [t=22:40] [CLASS] $\int\sec x\,dx$. Answer: $\ln(\sec x+\tan x)+C$.

Q16 [t=22:40] [CLASS] $\int\dfrac{e^x-e^{-x}}{e^x+e^{-x}}\,dx$. Answer: $\ln(e^x+e^{-x})+C$.

Q17 [t=22:40] [CLASS] $\int\dfrac{dx}{x\ln x}$. Answer: $\int\dfrac{1/x}{\ln x}dx=\ln(\ln x)+C$.

Q18 [t=22:40] [CLASS] $\int\dfrac{dx}{\tan^{-1}x\,(1+x^2)}$. Answer: $\ln(\tan^{-1}x)+C$.

Q19 [t=22:40] [CLASS] $\int\dfrac{\sin2x}{1+\sin^2x}\,dx$. Answer: $\ln(1+\sin^2x)+C$.

Q20 [t=22:40] [CLASS] $\int\dfrac{\sin2x}{1+5\sin^2x}\,dx$.
Answer (mine): $\frac15\ln(1+5\sin^2x)+C$ (no answer shown on the board).

Q21 [t=22:40] [CLASS] $\int\dfrac{dx}{\ln(\sin x)\tan x}$.
Answer: $\int\dfrac{\cot x}{\ln(\sin x)}dx=\ln\big(\ln(\sin x)\big)+C$.

Q22 [t=29:35] [CLASS] $\int\dfrac{dx}{x+\sqrt x}$.
Answer: $2\ln(1+\sqrt x)+C$.
Worked: $\int\dfrac{dx}{\sqrt x(1+\sqrt x)}=2\int\dfrac{1/(2\sqrt x)}{1+\sqrt x}dx$.

Q23 [t=29:35] [CLASS] $\int\dfrac{dx}{e^x+1}$.
Answer: $x-\ln(e^x+1)+C$.
Worked: $\int\dfrac{(e^x+1)-e^x}{e^x+1}dx$.

All formulas and answers checked by differentiation with sympy.

**Syllabus topic**: 4. Calculus: indefinite integration (standard integrals, substitution, integration by parts).

## Class 35: Integration by substitution; $\int e^x[f(x)+f'(x)]\,dx$ (https://www.youtube.com/watch?v=u4vXHyZqYKw)

Board heading: "Integration (contd.)". Part of the class is a Zoom recording.

**Notes**

*Standard forms for substitution*
- $\int\dfrac{f'(x)}{f(x)}\,dx=\ln f(x)+C$.
- $\int[f(x)]^n f'(x)\,dx=\dfrac{[f(x)]^{n+1}}{n+1}+C$ $(n\ne-1)$.
- Method: spot $f'(x)$ next to a power or reciprocal of $f(x)$; multiply and divide by a constant if needed (e.g. $\int\frac{x+1}{x^2+2x+3}dx=\frac12\int\frac{2(x+1)}{x^2+2x+3}dx$). Also $\frac{d(\sin^2x)}{dx}=2\sin x\cos x=\sin2x$.

*Exponential rule*
- $\int e^x\big[f(x)+f'(x)\big]\,dx=e^xf(x)+C$.
- Method: rewrite the integrand as $e^x(f+f')$, e.g. by splitting $\frac{x}{(x+1)^2}=\frac{(x+1)-1}{(x+1)^2}=\frac1{x+1}-\frac1{(x+1)^2}$, or $\frac{x^2+1-2x}{(x^2+1)^2}=\frac1{x^2+1}-\frac{2x}{(x^2+1)^2}$ (using $\frac{d}{dx}(x^2+1)^{-1}=-\frac{2x}{(x^2+1)^2}$).

**Questions**

Q1 [t=00:55] [CLASS] $\int\dfrac{x+1}{x^2+2x+3}\,dx$.
Answer: $\frac12\ln(x^2+2x+3)+C=\ln\sqrt{x^2+2x+3}+C$.

Q2 [t=01:35] [CLASS] $\int\dfrac{e^x}{1+e^x}\,dx$.
Answer: $\ln(1+e^x)+C$.

Q3 [t=02:40] [CLASS] $\int\tan^3x\,dx+\int\tan^5x\,dx$.
Answer: $\dfrac{\tan^4x}4+C$.
Worked: $\int\tan^3x(1+\tan^2x)\,dx=\int\tan^3x\sec^2x\,dx$.

Q4 [t=04:30] [CLASS] $\int\dfrac{\sin^9x}{\cos^{11}x}\,dx$.
Answer: $\dfrac{\tan^{10}x}{10}+C$.
Worked: $\int\tan^9x\sec^2x\,dx$.

Q5 [t=05:10] [CLASS] $\int\sqrt{1+\sin^2x}\,\sin2x\,dx$.
Answer: $\frac23(1+\sin^2x)^{3/2}+C$.
Worked: $\frac{(1+\sin^2x)^{1/2+1}}{1/2+1}$.

Q6 [t=07:20] [CLASS] $\int\dfrac{\sqrt{1+\ln(\sin x)}}{\tan x}\,dx$.
Answer: $\frac23\big(1+\ln(\sin x)\big)^{3/2}+C$.
Worked: $=\int\sqrt{1+\ln(\sin x)}\,\cot x\,dx$.

Q7 [t=02:40] [CLASS] $\int\sin^5x\cos x\,dx$.
Answer: $\dfrac{\sin^6x}6+C$.

Q8 [t=02:40] [CLASS] $\int\cos^4x\sin x\,dx$.
Answer: $-\dfrac{\cos^5x}5+C$. The board shows $\dfrac{\cos^5x}{5}+C$ with the left side under the teacher's hand; the minus sign is required (check: $\frac{d}{dx}\cos^5x=-5\cos^4x\sin x$).

Q9 [t=02:40] [CLASS] $\int\operatorname{cosec}^4x\cot x\,dx$.
Answer (mine): $-\dfrac{\operatorname{cosec}^4x}4+C$. The board shows only the step $\int\operatorname{cosec}^3x(-\operatorname{cosec}x\cot x)\,dx$ with a leading minus.

Q10 [t=02:40] [CLASS] $\int\dfrac{1+\ln x}{x}\,dx$.
Answer (mine): $\dfrac{(1+\ln x)^2}2+C$ (no answer captured).

Q11 [t=02:40] [CLASS] $\int\dfrac{(1+2\sqrt x)^5}{\sqrt x}\,dx$.
Answer: $\dfrac{(1+2\sqrt x)^6}6+C$.

Q12 [t=02:40] [CLASS] $\int\cot^3x\operatorname{cosec}^2x\,dx$.
Answer (mine): $-\dfrac{\cot^4x}4+C$ (the board answer starts "$\cot^3x\ldots$" and is hidden by the hand).

Q13 [t=10:40] [CLASS] $\int(1+\tan x+\tan^2x)e^x\,dx$.
Answer: $e^x\tan x+C$.
Worked: $\int e^x(\tan x+\sec^2x)\,dx$.

Q14 [t=10:40] [CLASS] $\int e^x\operatorname{cosec}x(1-\cot x)\,dx$.
Answer: $e^x\operatorname{cosec}x+C$.
Worked: $e^x(\operatorname{cosec}x-\operatorname{cosec}x\cot x)$.

Q15 [t=10:40] [CLASS] $\int\dfrac{e^x(x\ln x+1)}x\,dx$.
Answer: $e^x\ln x+C$.
Worked: $\int e^x(\ln x+\frac1x)\,dx$.

Q16 [t=10:40] [CLASS] $\int e^x\sin x\,dx+\int e^x\cos x\,dx$.
Answer: $e^x\sin x+C$.

Q17 [t=10:40] [CLASS] $\int e^x\dfrac{x+1}{(x+2)^2}\,dx$.
Answer: $\dfrac{e^x}{x+2}+C$.
Worked: $\int e^x\Big(\frac1{x+2}-\frac1{(x+2)^2}\Big)dx$.

Q18 [t=10:40] [CLASS] $\int e^x\dfrac{x}{(x+1)^2}\,dx$.
Answer: $\dfrac{e^x}{x+1}+C$.
Worked: $e^x\Big(\frac1{x+1}-\frac1{(x+1)^2}\Big)$.

Q19 [t=10:40] [CLASS] $\int\dfrac{e^x(2x+1)}{\sqrt x}\,dx$ (first written as $e^x(x+1)/\sqrt x$, then corrected on the board to $2x+1$).
Answer: $2\sqrt x\,e^x+C$.
Worked: $\int e^x\Big(2\sqrt x+\frac1{\sqrt x}\Big)dx$.

Q20 [t=10:40] [CLASS] $\int x^2e^x\,dx+\int2xe^x\,dx$.
Answer: $e^xx^2+C$.

Q21 [t=10:40] [CLASS] $\int e^x(\sin^2x+1+\sin2x)\,dx$.
Answer (mine): $e^x(1+\sin^2x)+C$ (not solved on screen).
Worked: $f=1+\sin^2x$, $f'=\sin2x$.

Q22 [t=10:40] [CLASS] $\int e^x\Big(\tan^{-1}x+\dfrac1{1+x^2}\Big)dx$.
Answer (mine): $e^x\tan^{-1}x+C$ (not solved on screen).

Q23 [t=18:20] [CLASS] $\int e^x\Big[\dfrac{x-1}{x^2+1}\Big]^2dx$.
Answer: $\dfrac{e^x}{1+x^2}+C$.
Worked: $\int e^x\dfrac{x^2+1-2x}{(x^2+1)^2}dx=\int e^x\Big(\frac1{x^2+1}-\frac{2x}{(x^2+1)^2}\Big)dx$.

Q24 [t=18:20] [CLASS] $\int e^x\dfrac{2+\sin2x}{\cos^2x}\,dx$ (first written with $1+\sin2x$, then changed to $2+\sin2x$ on the board).
Answer: $2e^x\tan x+C$.
Worked: $\int e^x\Big(2\sec^2x+\frac{2\sin x\cos x}{\cos^2x}\Big)dx=\int e^x(2\sec^2x+2\tan x)\,dx$.

All answers checked by differentiation with sympy.

**Syllabus topic**: 4. Calculus: indefinite integration (substitution; $e^x[f+f']$ rule).

## Class 36: $\int[f+xf']\,dx$; integration by parts (ILATE, repeated/tabular parts) (https://www.youtube.com/watch?v=ZPq88hA3kCE)

Most of the class is a Zoom recording of the whiteboard.

**Notes**

*Product rule in reverse*
- $\int\big[f(x)+xf'(x)\big]\,dx=x\,f(x)+C$ (since $\frac{d}{dx}[xf(x)]=f+xf'$).

*Integration by parts*
- $\int u\,v\,dx=u\int v\,dx-\int\Big(\dfrac{du}{dx}\int v\,dx\Big)dx$.
- Choose $u$ (first) and $v$ (second) by the order ILATE: I = inverse trigonometric, L = logarithmic, A = algebraic, T = trigonometric, E = exponential.
- For $\int\ln x\,dx$, $\int\tan^{-1}x\,dx$, $\int\sin^{-1}x\,dx$, $\int|x|\,dx$: take the second function $v=1$.
- $\int|x|\,dx$: $I=|x|\cdot x-\int\frac{x}{|x|}x\,dx=x|x|-\int\frac{|x|^2}{|x|}dx=x|x|-I$, so $I=\dfrac{x|x|}2+C$.

*Special case of by parts (tabular method), $u=x^n$, $n$ a natural number*
- $\int u\,v\,dx=u\,v_1-u'\,v_2+u''\,v_3-u'''\,v_4+\cdots$, where $v_1,v_2,\ldots$ are successive integrals of $v$ and $u',u'',\ldots$ successive derivatives of $u$ (signs alternate; stop when the derivative of $u$ becomes 0).

*Other standard forms*
- $\int[f(x)]^nf'(x)\,dx=\dfrac{[f(x)]^{n+1}}{n+1}+C$.
- $\int e^{f(x)}f'(x)\,dx=e^{f(x)}+C$, e.g. $\int e^{\sin x}\cos x\,dx=e^{\sin x}+C$.
- $\int a^{f(x)}f'(x)\,dx=\dfrac{a^{f(x)}}{\ln a}+C$; $\int a^x\,dx=\dfrac{a^x}{\ln a}+C$.

**Questions**

Q1 [t=02:40] [CLASS] $\int\tan^{-1}x\,dx+\int\dfrac{x}{1+x^2}\,dx$.
Answer: $x\tan^{-1}x+C$.

Q2 [t=02:40] [CLASS] $\int e^{\sin x}\,dx+\int xe^{\sin x}\cos x\,dx$.
Answer: $xe^{\sin x}+C$.

Q3 [t=02:40] [CLASS] $\int e^{\tan^{-1}x}\,dx+\int\dfrac{xe^{\tan^{-1}x}}{1+x^2}\,dx$.
Answer: $e^{\tan^{-1}x}\cdot x+C$.

Q4 [t=02:40] [CLASS] $\int\ln(\sin x)\,dx+\int x\cot x\,dx$.
Answer: $x\ln(\sin x)+C$.

Q5 [t=02:40] [CLASS] $\int\sin\sqrt x\,dx+\int\dfrac{\cos(\sqrt x)\sqrt x}{2}\,dx$.
Answer: $x\sin\sqrt x+C$.
Worked: $f=\sin\sqrt x$, $xf'=\dfrac{x\cos\sqrt x}{2\sqrt x}=\dfrac{\sqrt x\cos\sqrt x}2$.

Q6 [t=07:20] [CLASS] $\int xe^x\,dx$.
Answer: $xe^x-e^x+C$.
Worked: $x\int e^xdx-\int\big(\frac{dx}{dx}\int e^xdx\big)dx=xe^x-\int1\cdot e^xdx$.

Q7 [t=07:20] [CLASS] $\int\ln x\,dx$.
Answer: $x\ln x-x+C$.
Worked: $\int\ln x\cdot1\,dx=\ln x\cdot x-\int\frac1x\cdot x\,dx$.

Q8 [t=09:35] [CLASS] $\int(\ln x)^2\,dx$.
Answer (mine): $x(\ln x)^2-2x\ln x+2x+C$ (board reaches $(\ln x)^2x-\int2\ln x\cdot\frac1x\cdot x\,dx$; the final line is hidden).

Q9 [t=10:10] [CLASS] $\int e^x\cdot3^x\,dx$.
Answer: $\int(3e)^xdx=\dfrac{(3e)^x}{\ln(3e)}+C$.

Q10 [t=11:05] [CLASS] $\int|x|\,dx$.
Answer: $\dfrac{x|x|}2+C$.

Q11 [t=12:25] [CLASS] $\int\tan^{-1}x\,dx$.
Answer (mine): $x\tan^{-1}x-\frac12\ln(1+x^2)+C$ (board reaches $\tan^{-1}x\cdot x-\int\frac{x}{1+x^2}dx$).

Q12 [t=15:05] [CLASS] $\int\sin^{-1}x\,dx$.
Answer: $x\sin^{-1}x+\sqrt{1-x^2}+C$.
Worked: $x\sin^{-1}x+\frac12\int(1-x^2)^{-1/2}(-2x)\,dx$ (corrected: the factor must be $(-2x)$ for the $f^nf'$ form; no minus is visible on the board, but the board's final answer is correct).

Q13 [t=15:35] [CLASS] $\int x\cos^2x\,dx$.
Answer (mine): $\dfrac{x^2}4+\dfrac{x\sin2x}4+\dfrac{\cos2x}8+C$.
Worked: $\frac12\Big[\int x\,dx+\int x\cos2x\,dx\Big]=\frac12\Big[\frac{x^2}2+x\frac{\sin2x}2-\int\frac{\sin2x}2dx\Big]$ (the board stops here).

Q14 [t=17:00] [CLASS] $\int xe^{3x}\,dx$ (tabular method).
Answer: $\dfrac{xe^{3x}}3-\dfrac{e^{3x}}9+C$.

Q15 [t=17:00] [CLASS] $\int x^2e^{2x}\,dx$.
Answer: $\dfrac{x^2e^{2x}}2-\dfrac{2xe^{2x}}4+\dfrac{2e^{2x}}8+C$.

Q16 [t=17:00] [CLASS] $\int x^2\cos2x\,dx$.
Answer (mine): $\dfrac{x^2\sin2x}2+\dfrac{x\cos2x}2-\dfrac{\sin2x}4+C$ (not solved on screen).

Q17 [t=17:00] [CLASS] $\int x^3\sin4x\,dx$.
Answer: $-\dfrac{x^3\cos4x}4+\dfrac{3x^2\sin4x}{16}+\dfrac{6x\cos4x}{64}-\dfrac{6\sin4x}{256}+C$.
Worked: $(x^3)\big(-\frac{\cos4x}4\big)-(3x^2)\big(-\frac{\sin4x}{16}\big)+(6x)\big(\frac{\cos4x}{16\times4}\big)-(6)\big(\frac{\sin4x}{64\times4}\big)$.

Q18 [t=21:00] [CLASS] $\int x^2e^{2x}\,dx+\int xe^{2x}\,dx+\int e^{2x}\,dx$.
Answer (mine): $\dfrac{e^{2x}(x^2+1)}2+C$ (board sets up $\int(x^2+x+1)e^{2x}dx$ with $u=x^2+x+1$, $v=e^{2x}$; the result is not legible).
Worked: $(x^2+x+1)\frac{e^{2x}}2-(2x+1)\frac{e^{2x}}4+2\cdot\frac{e^{2x}}8$.

All answers checked by differentiation with sympy.

**Syllabus topic**: 4. Calculus: indefinite integration (integration by parts, reverse product rule, substitution forms).
