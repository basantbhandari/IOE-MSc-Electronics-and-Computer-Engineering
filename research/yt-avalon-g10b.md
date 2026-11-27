# Avalon Space, IOE MSc Entrance Preparation: group g10b (Maths classes 56-57, transforms)

- Group: g10b
- Classes: 56, 57
- Topics: transforms (Laplace transform, inverse Laplace transform, Fourier series); class 56 also has a calculus revision block (limit, derivative of an integral, Euler's theorem, nth derivative, beta and gamma functions).
- Channel: Avalon Space (https://www.youtube.com/channel/UCaVvPpO3EuNXD10QzxE_G1g)
- Videos:
  - Class 56: https://www.youtube.com/watch?v=3emnmuRZoJg (1:03:17)
  - Class 57: https://www.youtube.com/watch?v=WhuIsUxgVrM (39:24)
- Source of content: the screen only (handwriting on a blank digital page, read from keyframes taken just before each page was cleared). Times are MM:SS in the video and give the moment the finished page is on screen.

## Class 56: Laplace transform and inverse Laplace transform; calculus revision (https://www.youtube.com/watch?v=3emnmuRZoJg)

### Notes

**Definition**
- $L[f(t)] = \int_0^\infty e^{-st} f(t)\,dt = F(s)$.

**Must-know transforms**
- $L[1] = \dfrac{1}{s}$
- $L[e^{at}] = \dfrac{1}{s-a}$, $L[e^{-at}] = \dfrac{1}{s+a}$
- $L[t^n] = \dfrac{\Gamma(n+1)}{s^{n+1}}$; for integer $n$: $L[t^n] = \dfrac{n!}{s^{n+1}}$ (circled)
- $L[\cos at] = \dfrac{s}{s^2+a^2}$, $L[\sin at] = \dfrac{a}{s^2+a^2}$
- $L[\cosh at] = \dfrac{s}{s^2-a^2}$, $L[\sinh at] = \dfrac{a}{s^2-a^2}$ (arrows: same as cos/sin with $+a^2 \to -a^2$)

**First shifting theorem**
- If $L[f(t)] = F(s)$ then $L[e^{at}f(t)] = F(s-a)$ and $L[e^{-at}f(t)] = F(s+a)$.
- Trick shown: write the transform of $f$ alone, then replace $s$ by $s-a$ (e.g. $L[\sin t]=\frac{1}{s^2+1} \Rightarrow L[e^{-2t}\sin t] = \frac{1}{(s+2)^2+1}$).

**Some results** (if $L[f(t)] = F(s)$)
1. Change of scale: $L[f(at)] = \dfrac{1}{a}F\!\left(\dfrac{s}{a}\right)$.
2. Derivatives: $L[f'(t)] = sL[f(t)] - f(0)$; $L[f''(t)] = s^2L[f(t)] - sf(0) - f'(0)$; $L[f'''(t)] = s^3L[f(t)] - s^2f(0) - sf'(0) - f''(0)$.
3. Integral: $L\left[\int_0^t f(u)\,du\right] = \dfrac{F(s)}{s}$.
4. Multiplication by $t^n$: $L[t^n f(t)] = (-1)^n \dfrac{d^nF(s)}{ds^n}$ ($n$ a positive integer). E.g. $L[t^2f(t)] = (-1)^2\dfrac{d^2F}{ds^2}$.
5. Division by $t$: $L\left[\dfrac{f(t)}{t}\right] = \int_s^\infty F(s)\,ds$, better written $\int_s^\infty F(u)\,du$ (lower limit $s$, upper $\infty$; the teacher crossed out forms such as $\int_0^\infty$, $\int_s^\infty \frac{f(t)}{t}$, $\int_s^\infty t f(t)\,dt$).

**Unit step function and second shifting theorem**
- $u(t-a) = 1$ if $t>a$, $0$ if $t<a$ (graph: jump at $t=a$). $L[u(t-a)] = \dfrac{e^{-as}}{s}$. Also $u(t) = u(t-0)$.
- Second shifting: $L[u(t-a)f(t-a)] = e^{-as}F(s)$; $L[u(t-a)f(t)] = e^{-as}L[f(t+a)]$.

**Inverse Laplace transform**
- $L[f(t)] = F(s) \Rightarrow L^{-1}[F(s)] = f(t)$.
- $L^{-1}\left[\dfrac{1}{s^{n+1}}\right] = \dfrac{t^n}{n!}$.
- Methods used: adjust constants to match a standard form, partial fractions, first shift in reverse ($L^{-1}[F(s-a)] = e^{at}f(t)$), and $L^{-1}[F(s)/s] = \int_0^t f(u)\,du$.
- Side note: the variable of a definite integral is a dummy: $\int_1^2 x^2\,dx = \int_1^2 y^2\,dy$.

**Convolution theorem**
- $(f*g)(t) = \int_0^t f(u)g(t-u)\,du = \int_0^t g(u)f(t-u)\,du$, so $f*g = g*f$. (corrected: the board writes the upper limit as $\infty$; for the Laplace convolution it is $t$)
- $L[(f*g)(t)] = L[f(t)]\times L[g(t)]$.

**Beta and gamma functions** (calculus revision)
- $\beta(m,n) = \int_0^1 x^{m-1}(1-x)^{n-1}\,dx$, $m>0, n>0$.
- $\Gamma(n) = \int_0^\infty e^{-x}x^{n-1}\,dx$; $\Gamma(n+1) = n\Gamma(n) = n!$ for positive integer $n$; so $\int_0^\infty e^{-x}x^n\,dx = \Gamma(n+1) = n!$.
- $\beta(m,n) = \dfrac{\Gamma(m)\Gamma(n)}{\Gamma(m+n)}$; $\Gamma(1/2) = \sqrt{\pi}$.
- $\Gamma(m)\Gamma(1-m) = \dfrac{\pi}{\sin m\pi}$, $0<m<1$.
- $\int_0^{\pi/2}\sin^p\theta\cos^q\theta\,d\theta = \dfrac{\Gamma\left(\frac{p+1}{2}\right)\Gamma\left(\frac{q+1}{2}\right)}{2\Gamma\left(\frac{p+q+2}{2}\right)}$ (corrected: the board shows $\cos^2\theta$; the exponent is $q$).

**Other calculus revision**
- Euler's theorem: if $f(x,y) = x^n\phi(y/x)$ (homogeneous of degree $n$) then $x\frac{\partial u}{\partial x} + y\frac{\partial u}{\partial y} = nu$.
- Derivative of an integral with variable upper limit: $\frac{d}{dx}\int_1^{g(x)} h(t)\,dt = h(g(x))\,g'(x)$ (shown by example).

### Questions

Q1 [t=07:00] [CLASS] $L[\sin t]$
Answer: $\dfrac{1}{s^2+1}$
Worked: $L[\sin at]$ with $a=1$.

Q2 [t=07:00] [CLASS] $L[\sin^{-1}t] + L[\cos^{-1}t]$
Answer: $\dfrac{\pi}{2s}$
Worked: linearity: $L[\sin^{-1}t+\cos^{-1}t] = L[\pi/2] = \frac{\pi}{2}L[1] = \frac{\pi}{2s}$.

Q3 [t=07:00] [CLASS] $L[\sin^2 t] + L[\cos^2 t]$
Answer: $\dfrac{1}{s}$
Worked: $L[\sin^2t+\cos^2t] = L[1]$.

Q4 [t=07:00] [CLASS] $L[\cos 2t]$
Answer: $\dfrac{s}{s^2+4}$

Q5 [t=07:00] [CLASS] $L[t^3]$
Answer: $\dfrac{3!}{s^4} = \dfrac{6}{s^4}$

Q6 [t=07:00] [CLASS] $L[e^{2t}]$
Answer: $\dfrac{1}{s-2}$

Q7 [t=07:00] [CLASS] $L[e^{-2t}]$
Answer: $\dfrac{1}{s+2}$

Q8 [t=07:00] [CLASS] $L[\cosh 4t]$
Answer: $\dfrac{s}{s^2-4^2} = \dfrac{s}{s^2-16}$

Q9 [t=07:00] [CLASS] $L[\sinh 3t]$
Answer: $\dfrac{3}{s^2-9}$

Q10 [t=11:48] [CLASS] $L[e^{-2t}\sin t]$
Answer: $\dfrac{1}{(s+2)^2+1}$
Worked: first shift, $s \to s+2$ in $\frac{1}{s^2+1}$.

Q11 [t=11:48] [CLASS] $L[t^3e^{3t}]$
Answer: $\dfrac{3!}{(s-3)^4} = \dfrac{6}{(s-3)^4}$
Worked: $L[t^3] = 3!/s^4$, $s\to s-3$.

Q12 [t=11:48] [CLASS] $L[e^{-2t}\cosh 4t]$
Answer: $\dfrac{s+2}{(s+2)^2-16}$

Q13 [t=11:48] [CLASS] $L[e^{2t}\sinh 3t]$
Answer: $\dfrac{3}{(s-2)^2-9}$

Q14 [t=11:48] [CLASS] $L[e^{3t}\cos 4t]$
Answer: $\dfrac{s-3}{(s-3)^2+16}$

Q15 [t=11:48] [CLASS] $L[e^{4t}t^4]$
Answer: $\dfrac{4!}{(s-4)^5} = \dfrac{24}{(s-4)^5}$

Q16 [t=21:16] [CLASS] $L[t\sin t]$
Answer: $\dfrac{2s}{(s^2+1)^2}$
Worked: $(-1)\frac{d}{ds}\frac{1}{s^2+1} = (-1)(-1)(s^2+1)^{-2}\cdot 2s$.

Q17 [t=21:16] [CLASS] $L[te^{-2t}]$
Answer: $\dfrac{1}{(s+2)^2}$
Worked: two ways shown: $(-1)\frac{d}{ds}\frac{1}{s+2}$, or $L[t] = 1/s^2$ then first shift $s\to s+2$: $\frac{1!}{(s+2)^2}$.

Q18 [t=21:16] [CLASS] $L\left[\int_0^t \sin t\,dt\right]$
Answer: $\dfrac{1}{s(s^2+1)}$
Worked: $F(s)/s$ with $F = \frac{1}{s^2+1}$.

Q19 [t=32:04] [CLASS] $L^{-1}\left(\frac{1}{s}\right)$
Answer: $1$

Q20 [t=32:04] [CLASS] $L^{-1}\left(\frac{e^{-2s}}{s}\right)$
Answer: $u(t-2)$
Worked: $L[u(t-a)] = e^{-as}/s$.

Q21 [t=32:04] [CLASS] $L^{-1}\left(\frac{1}{s^2+4}\right)$
Answer: $\frac{1}{2}\sin 2t$
Worked: $\frac12 L^{-1}\left(\frac{2}{s^2+2^2}\right)$.

Q22 [t=32:04] [CLASS] $L^{-1}\left(\frac{s}{s^2-9}\right)$
Answer: $\cosh 3t$

Q23 [t=32:04] [CLASS] $L^{-1}\left(\frac{1}{s^2-3}\right)$
Answer: $\frac{1}{\sqrt3}\sinh(\sqrt3\,t)$
Worked: $\frac{1}{\sqrt3}L^{-1}\left(\frac{\sqrt3}{s^2-(\sqrt3)^2}\right)$.

Q24 [t=32:04] [CLASS] $L^{-1}\left(\frac{1}{s^4}\right)$
Answer: $\dfrac{t^3}{3!}$
Worked: $L^{-1}[1/s^{n+1}] = t^n/n!$.

Q25 [t=32:04] [CLASS] $L^{-1}\left(\frac{1}{s+2}\right)$
Answer: $e^{-2t}$

Q26 [t=32:04] [CLASS] $L^{-1}\left(\frac{1}{s-1}\right)$
Answer: $e^{t}$

Q27 [t=34:04] [CLASS] Find $L[f(t)]$ where $f(t) = K$ for $0<t<c$, $0$ for $t\ge c$.
Answer: $\dfrac{K(1-e^{-cs})}{s}$
Worked: $\int_0^c Ke^{-st}\,dt + \int_c^\infty 0 = K\left[\frac{e^{-st}}{-s}\right]_0^c = K\left(\frac{e^{-cs}}{-s}+\frac1s\right)$.

Q28 [t=44:16] [CLASS] $L^{-1}\left[\frac{1}{(s+1)(s+2)}\right]$
Answer: $e^{-t} - e^{-2t}$
Worked: partial fractions $\frac{1}{s+1} - \frac{1}{s+2}$.

Q29 [t=44:16] [CLASS] $L^{-1}\left[\frac{1}{s(s+1)}\right]$
Answer: $\int_0^t e^{-u}\,du$ (= $1-e^{-t}$, evaluated by me)
Worked: $L^{-1}\left[\frac{F(s)}{s}\right] = \int_0^t f(u)\,du$ with $F = \frac{1}{s+1}$.

Q30 [t=44:16] [CLASS] $L^{-1}\left[\frac{s-1}{(s-1)^2+4}\right]$
Answer: $e^{t}\cos 2t$

Q31 [t=44:16] [CLASS] $L^{-1}\left[\frac{s+2}{(s+2)^2+9}\right]$
Answer: $e^{-2t}\cos 3t$

Q32 [t=44:16] [CLASS] $L^{-1}\left[\frac{1}{(s+3)^4}\right]$
Answer: $e^{-3t}\dfrac{t^3}{3!}$

Q33 [t=36:24] [CLASS] If $f(t) = e^{2\ln t}$, find $L[f(t)]$.
Answer (mine): $\dfrac{2}{s^3}$
Worked: the board simplifies $e^{2\ln t} = e^{\ln t^2} = t^2$; then $L[t^2] = 2!/s^3$.

Q34 [t=49:28] [CLASS] $y_n$ (the $n$th derivative) of $y = \dfrac{1}{ax+b}$ is
a) $\dfrac{(-1)^n a^n n!}{(ax+b)^{n+1}}$ b) $\dfrac{(-1)^{n+1}\ldots}{(ax+b)^n}$ [partly illegible] c) $\dfrac{(-1)^n a^n (n-1)!}{(ax+b)^{n+1}}$ d) $\dfrac{(-1)^n a^n n!}{(ax+b)^n}$
Answer: a
Worked: check by $n=1$: $y_1 = \frac{-a}{(ax+b)^2}$ (eliminates b, d); $n=2$: $y_2 = \frac{2a^2}{(ax+b)^3}$ (eliminates c).

Q35 [t=53:32] [CLASS] $\lim_{x\to\infty}\dfrac{2^{x+1}-3^{x+1}}{2^x-3^x}$
Answer: $3$
Worked: divide by $3^{x+1}$: $\frac{(2/3)^{x+1}-1}{(2/3)^x\cdot\frac13-\frac13} \to \frac{0-1}{0-1/3} = 3$. (Teacher also suggested checking with $x=1000$.)

Q36 [t=53:32] [CLASS] If $u = \int_1^{x^2}\sqrt{t^2+3}\,dt$, find $\frac{du}{dx}$ at $x=1$.
Answer: $4$
Worked: $\frac{du}{dx} = \sqrt{(x^2)^2+3}\cdot 2x$; at $x=1$: $\sqrt{4}\cdot 2 = 4$.

Q37 [t=54:56] [CLASS] If $u = x^3\sin(y^3/x^3)$ [partly illegible], find $x\frac{\partial u}{\partial x} + y\frac{\partial u}{\partial y}$.
Answer: $3u$
Worked: $u$ is homogeneous of degree 3 ($x^n\phi(y/x)$ form); Euler's theorem gives $nu = 3u$.

Q38 [t=58:56] [CLASS] $\int_0^\infty e^{-x}x^5\,dx$
Answer: $\Gamma(6) = 5! = 120$

Q39 [t=63:12] [CLASS] $\Gamma(3/4)\,\Gamma(1/4)$
Answer: $\dfrac{\pi}{\sin(3\pi/4)}$ (= $\sqrt2\,\pi$, evaluated by me)
Worked: $\Gamma(3/4)\Gamma(1-3/4)$ with $\Gamma(m)\Gamma(1-m) = \pi/\sin m\pi$.

Q40 [t=63:12] [CLASS] $\Gamma(5/2)$
Answer (mine): $\dfrac{3\sqrt\pi}{4}$
Worked (board): $\Gamma(3/2+1) = \frac32\Gamma(3/2) = \frac32\Gamma(1+\frac12) = \frac32\cdot\frac12\Gamma(\frac12)$, with $\Gamma(1/2)=\sqrt\pi$.

All answers checked with sympy (g10b_chk56.py); no disagreement with the teacher.

### Syllabus topic
- Transforms: Laplace transform (definition, standard transforms, first and second shifting, unit step, derivative/integral/multiplication-by-$t$/division-by-$t$ rules, convolution, inverse Laplace transform).
- Calculus: limits (Q35), ordinary and partial differentiation (Q34, Q36, Q37), definite integration (beta and gamma functions, Q38-Q40).
- Fourier series was not covered in this video despite the title.

### Off-syllabus
- None.

## Class 57: Fourier series (periodic, even and odd functions; Fourier coefficients; half-range series) (https://www.youtube.com/watch?v=WhuIsUxgVrM)

Recording: a PDF ("MSC.pdf", pages 10-16 of 20) annotated in the Edge PDF viewer and scrolled while writing; read from frames sampled every 4 s (kept where the page changed). The first ~2 min is an intro animation.

### Notes

**Periodic function**
- $f(x+T) = f(x)$ for all $x$, $T>0$ (sketch: a triangular wave with period 1, marked at $x$ and $x+1$).
- Trigonometric functions are periodic: $\sin x, \cos x, \cot x, \tan x$.
  1. $\sin x$, $\cos x$ have period $2\pi$; $\sin(ax)$ (and $\cos(ax)$) $\Rightarrow \dfrac{2\pi}{a}$.
  2. $\cot x$, $\tan x$ have period $\pi$; $\cot(ax)$, $\tan(ax) \Rightarrow \dfrac{\pi}{a}$.
- A constant shift does not change the period: period of $\sin(3x\pm2)$ is $2\pi/3$.
- Period of $|\sin(ax)|$ is $\dfrac{2\pi/a}{2} = \dfrac{\pi}{a}$ (graph: $|\sin x|$ has period $\pi$; graphs of $\sin 3x$ and $|\sin 3x|$ drawn). Graphs of $\tan x$ and $y=|\tan x|$ also sketched (asymptotes at $-\pi/2, \pi/2, 3\pi/2$) [partly illegible].
- Sum of periodic functions: period is the LCM of the periods (from example: $\sin x + \cot x$ has period $2\pi$).

**Even and odd functions**
- Even: $f(-x) = f(x)$; odd: $f(-x) = -f(x)$.
- Rules: odd $\pm$ odd = odd; even $\pm$ even = even; even $\times$ odd = odd; odd + even = neither; even $\times$ even = even; odd $\times$ odd = even.
- $e^x + e^{-x} = 2\cosh x$ (even).
- Know: $\int_{-a}^{a} f(x)\,dx = 0$ if $f$ is odd; $\int_{-a}^{a} f(x)\,dx = 2\int_0^a f(x)\,dx$ if $f$ is even.

**Fourier series on an interval of length $2\pi$**
- Let $f(x)$ be a $2\pi$-periodic function on $[\alpha, \alpha+2\pi]$. Then
  $f(x) = \dfrac{a_0}{2} + \sum_{n=1}^{\infty}\left[a_n\cos(nx) + b_n\sin(nx)\right]$ (1)
  with $a_n = \dfrac{1}{\pi}\int_\alpha^{\alpha+2\pi} f(x)\cos(nx)\,dx$, $n = 0,1,2,\ldots$ and $b_n = \dfrac{1}{\pi}\int_\alpha^{\alpha+2\pi} f(x)\sin(nx)\,dx$, $n = 1,2,3,\ldots$
- (1) is the Fourier series of $f$ on $[\alpha,\alpha+2\pi]$; common intervals $[0,2\pi]$, $[-\pi,\pi]$ (both length $2\pi$).

**Fourier series on $(-L, L)$ (length $2L$)**
- For a $2L$-periodic $f$ on $(-L,L)$: $f(x) = \dfrac{a_0}{2} + \sum_{n=1}^{\infty}\left[a_n\cos\dfrac{n\pi x}{L} + b_n\sin\dfrac{n\pi x}{L}\right]$, with
  $a_0 = \dfrac1L\int_{-L}^{L} f(x)\,dx$, $a_n = \dfrac1L\int_{-L}^{L} f(x)\cos\dfrac{n\pi x}{L}\,dx$, $b_n = \dfrac1L\int_{-L}^{L} f(x)\sin\dfrac{n\pi x}{L}\,dx$.
- If $f$ is even ($f(-x)=f(x)$): $a_0 = \dfrac2L\int_0^L f(x)\,dx$, $a_n = \dfrac2L\int_0^L f(x)\cos\dfrac{n\pi x}{L}\,dx$, $b_n = 0$ (because $f(x)\sin\frac{n\pi x}{L}$ is odd), so $f(x) = \dfrac{a_0}{2} + \sum_{n=1}^\infty a_n\cos\dfrac{n\pi x}{L}$ (2): half-range Fourier cosine series on $(0,L)$.
- If $f$ is odd ($f(-x)=-f(x)$): $a_0 = 0$, $a_n = 0$, $b_n = \dfrac2L\int_0^L f(x)\sin\dfrac{n\pi x}{L}\,dx$, so $f(x) = \sum_{n=1}^\infty b_n\sin\dfrac{n\pi x}{L}$ (3): half-range Fourier sine series on $(0,L)$.
- Trick used in the examples: decide parity first; odd integrand over $[-\pi,\pi]$ gives 0 at once.

### Questions

Q1 [t=07:16] [CLASS] Period of $\sin x + \cot x$
Answer: $2\pi$

Q2 [t=07:16] [CLASS] Period of $\sin(2x)$
Answer: $2\pi/2 = \pi$

Q3 [t=07:16] [CLASS] Period of $\cos(x/2)$
Answer: $\dfrac{2\pi}{1/2} = 4\pi$

Q4 [t=07:16] [CLASS] Period of $\tan(x/2)$
Answer: $\dfrac{\pi}{1/2} = 2\pi$

Q5 [t=07:16] [CLASS] Period of $\cot(3x)$
Answer: $\pi/3$

Q6 [t=07:16] [CLASS] Period of $\sin(3x\pm2)$
Answer: $2\pi/3$

Q7 [t=09:00] [CLASS] Period of $|\sin x|$ and of $|\sin(3x)|$
Answer: $|\sin x|$: $\pi$ (on screen). $|\sin 3x|$: $\pi/3$ (mine, from the board rule $\frac{2\pi/a}{2}$; the board shows only the graph).

Q8 [t=17:12] [CLASS] $\sin x + \cos x$ is: a) odd b) even c) neither d) both
Answer: c) neither

Q9 [t=17:12] [CLASS] $f(x) = \sin^2 x + \cos^2 x$ is
Answer: even

Q10 [t=17:12] [CLASS] $f(x) = \sin x\cos x$ is
Answer: odd (odd $\times$ even)

Q11 [t=17:12] [CLASS] $f(x) = x^2 + \sin x$ is
Answer: neither (even + odd)

Q12 [t=17:12] [CLASS] $f(x) = \cos^3 x + x^2$ is
Answer: even

Q13 [t=17:12] [CLASS] $f(x) = x^3\sin x + 2$ is
Answer: even (odd $\times$ odd = even, plus a constant)

Q14 [t=17:12] [CLASS] $f(x) = e^x + e^{-x}$ is
Answer: even ($= 2\cosh x$)

Q15 [t=33:44] [CLASS] Fourier coefficient $a_0$ of $f(x) = \sin x$ on $(-\pi,\pi)$ is
Answer: $0$
Worked: $\sin x$ is odd, so $\int_{-\pi}^{\pi}\sin x\,dx = 0$.

Q16 [t=33:44] [CLASS] Fourier coefficient $b_1$ of $f(x) = x\sin x$ on $[-\pi,\pi]$
Answer: $0$
Worked: $x\sin x$ is even, so $b_n = 0$ (even $f$ $\Rightarrow$ $f(x)\sin nx$ is odd).

Q17 [t=33:44] [CLASS] Fourier coefficient $a_0$ of $f(x) = x\cos x$ on $[-\pi,\pi]$
Answer: $0$ ($x\cos x$ is odd)

Q18 [t=35:48] [CLASS] Fourier coefficient $a_0$ of $f(x) = x\sin x$ on $[-\pi,\pi]$
Answer: $2$
Worked: $a_0 = \frac1\pi\int_{-\pi}^{\pi}x\sin x\,dx = \frac2\pi\int_0^\pi x\sin x\,dx = \frac2\pi\left[x(-\cos x) - 1\cdot(-\sin x)\right]_0^\pi = \frac2\pi\left[\pi\cdot 1 + 0 - 0\right] = 2$.

Q19 [t=35:48] [CLASS] Fourier coefficient $a_0$ of $f(x) = \cos x + \sin x$ on $[-\pi,\pi]$
Answer: $0$
Worked: the $\sin x$ part integrates to 0 (odd); $a_0 = \frac2\pi[\sin x]_0^\pi = 0$.

Q20 [t=39:20] [CLASS] Fourier coefficient $b_1$ of $f(x) = x + x^2$ on $[-\pi,\pi]$
Answer: $2$
Worked: $b_1 = \frac1\pi\int_{-\pi}^{\pi}(x+x^2)\sin x\,dx$; $x^2\sin x$ is odd so it drops; $= \frac1\pi\int_{-\pi}^{\pi}x\sin x\,dx + 0 = \frac2\pi\int_0^\pi x\sin x\,dx = 2$.

All answers checked with sympy (g10b_chk57.py: periods via `periodicity`, parity by substitution, coefficients by direct integration); no disagreement with the teacher.

### Syllabus topic
- Transforms: Fourier series (periodic functions, even/odd functions, Euler formulas for $a_0, a_n, b_n$ on $[\alpha,\alpha+2\pi]$ and $(-L,L)$, half-range cosine and sine series).
- Calculus (support): definite integrals of odd/even functions, integration by parts.

### Off-syllabus
- None.

