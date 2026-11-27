# Avalon Space, IOE MSc Entrance Preparation: Mathematics group g02

- Group: g02
- Classes: Mathematics Classes 7 to 13
- Topics: complex numbers (Classes 7, 8); permutation and combination (Classes 9 to 13)
- Channel: Avalon Space, https://www.youtube.com/channel/UCaVvPpO3EuNXD10QzxE_G1g
- Videos:
  - Class 7, Complex Number (26:27): https://www.youtube.com/watch?v=yzH7SivAZ_Q
  - Class 8, Complex Number (24:40): https://www.youtube.com/watch?v=fKnXbyZZTlM
  - Class 9, Permutation and Combination (24:01): https://www.youtube.com/watch?v=rSlrmjvWF0U
  - Class 10, Permutation and Combination (25:30): https://www.youtube.com/watch?v=wuaKlg7yHMU
  - Class 11, Permutation and Combination (24:58): https://www.youtube.com/watch?v=hH7VjBdmkYo
  - Class 12, Permutation and Combination (23:45): https://www.youtube.com/watch?v=F5umir7UmAU
  - Class 13, Permutation and Combination (23:51): https://www.youtube.com/watch?v=FvtanhdwRS8
- Method: board keyframes read frame by frame (captions not used). Every computed answer was
  checked with a sympy script.

## Class 7: Complex numbers (https://www.youtube.com/watch?v=yzH7SivAZ_Q)

**Syllabus topic**: Section A Mathematics, 2. Algebra: complex numbers.

### Notes

Definition
- $z = (x, y) = x + iy$; $i = (0, 1)$, $i^2 = -1$.
- Four consecutive powers of $i$ sum to zero: $i^n + i^{n+1} + i^{n+2} + i^{n+3} = 0$
  (e.g. $i^4 + i^5 + i^6 + i^7 = 0$).

Conjugate and modulus
- For $z = x + iy$: conjugate $\bar z = \overline{x + iy} = x - iy$.
- Modulus $|z| = |x + iy| = \sqrt{x^2 + y^2}$, the distance of $z$ from the origin $O$.
- Argand plane: real axis horizontal, imaginary axis vertical; $z = (x, y)$ and
  $\bar z = (x, -y)$ are mirror images in the real axis.
- To simplify a quotient, multiply numerator and denominator by the conjugate of the denominator:
  $\frac{1}{1+2i} = \frac{1}{1+2i}\cdot\frac{1-2i}{1-2i} = \frac{1-2i}{5}$.
- Modulus rules used: $|z_1 z_2| = |z_1|\,|z_2|$, $\left|\frac{z_1}{z_2}\right| = \frac{|z_1|}{|z_2|}$
  (no need to simplify the quotient first).

Square roots of $a + ib$
- Let $\sqrt{a+ib} = x + iy$. Formula:
  $x^2 = \frac{\sqrt{a^2+b^2} + a}{2}$, $y^2 = \frac{\sqrt{a^2+b^2} - a}{2}$.
- Sign rule: if $b > 0$, $x$ and $y$ have the same sign; if $b < 0$, $x$ and $y$ have opposite signs.

Cube roots of unity
- $z^3 = 1 \Rightarrow z^3 - 1 = 0 \Rightarrow (z-1)(z^2+z+1) = 0 \Rightarrow z = 1,\ z = \frac{-1 \pm i\sqrt3}{2}$.
- Cube roots: $1$ (real root), $\frac{-1+i\sqrt3}{2}$, $\frac{-1-i\sqrt3}{2}$ (imaginary roots).
- Notation: $\omega = \frac{-1+i\sqrt3}{2}$, $\omega^2 = \frac{-1-i\sqrt3}{2}$; the roots are $1, \omega, \omega^2$.
- Must know: $\omega^3 = 1$; $\omega^{\text{multiple of }3} = 1$; $1 + \omega + \omega^2 = 0$;
  $\omega = \frac{1}{\omega^2}$; $\omega^2 = \frac{1}{\omega}$.

### Questions

Q1 [t=02:14] [CLASS] $i^n + i^{n+1} + i^{n+2} + i^{n+3} = ?$
Answer: $0$
Worked: $i^n(1 + i + i^2 + i^3) = i^n(1 + i - 1 - i) = 0$.

Q2 [t=06:50] [CLASS] Conjugate of $z = 2i - 3$.
Answer: $\bar z = -2i - 3 = -3 - 2i$
Worked: change the sign of the imaginary part.

Q3 [t=08:36] [CLASS] Conjugate of $z = \frac{1}{1+2i}$.
Answer: $\bar z = \frac15 + \frac25 i$
Worked: $z = \frac{1}{1+2i}\cdot\frac{1-2i}{1-2i} = \frac{1-2i}{5} = \frac15 - \frac25 i$.

Q4 [t=10:00] [CLASS] Conjugate of $z = \frac{1+3i}{4+i}$.
Answer: $\bar z = \frac{7}{17} - \frac{11}{17} i$
Worked: $z = \frac{1+3i}{4+i}\cdot\frac{4-i}{4-i} = \frac{7+11i}{17}$.

Q5 [t=12:11] [CLASS] The conjugate of $z = \frac{2+3i}{5+2i}$ lies in which quadrant?
Answer: 4th quadrant ($\bar z = \frac{16}{29} - \frac{11}{29} i$)
Worked: $z = \frac{(2+3i)(5-2i)}{29} = \frac{10 - 4i + 15i + 6}{29} = \frac{16+11i}{29}$.

Q6 [t=15:00] [CLASS] If $x + iy = \frac{1+i}{3+4i}$, then $x^2 + y^2 = ?$
Answer: $\frac{2}{25}$
Worked: take modulus of both sides: $\sqrt{x^2+y^2} = \frac{|1+i|}{|3+4i|} = \frac{\sqrt2}{\sqrt{25}}$, square.

Q7 [t=15:00] [CLASS] If $z = (2+3i)(4+3i)$, then $|z| = ?$
Answer: $5\sqrt{13}$
Worked: $|z| = |2+3i|\,|4+3i| = \sqrt{13}\cdot\sqrt{25} = 5\sqrt{13}$.

Q8 [t=15:00] [CLASS] If $z = \frac{1+i}{2+i}$, $|z| = ?$
Answer: $\frac{\sqrt2}{\sqrt5}$
Worked: $|z| = \frac{|1+i|}{|2+i|}$.

Q9 [t=17:44] [CLASS] If $z_1 = i$, $z_2 = 2 + i$, then $|z_1 + z_2| = ?$
Answer: $\sqrt8 = 2\sqrt2$
Worked: $|i + 2 + i| = |2 + 2i| = \sqrt{4+4}$.

Q10 [t=21:30] [CLASS] Square roots of $5 + 12i$.
Answer: $\pm(3 + 2i)$
Worked: $x^2 = \frac{\sqrt{5^2+12^2}+5}{2} = 9$, $x = \pm3$; $y^2 = \frac{13-5}{2} = 4$, $y = \pm2$;
$b = 12 > 0$ so same signs: $3 + 2i$, $-3 - 2i$.

Q11 [t=25:40] [CLASS] $\left(-\frac12 - \frac{i\sqrt3}{2}\right)^{66} = ?$
Answer (mine): $1$
Worked: $\left(\frac{-1-i\sqrt3}{2}\right)^{66} = (\omega^2)^{66} = \omega^{132} = 1$ (132 is a multiple of 3).
The board ends at $\omega^{132}$; the value 1 follows from the rule shown and was checked with sympy.

## Class 8: Complex numbers (https://www.youtube.com/watch?v=fKnXbyZZTlM)

**Syllabus topic**: Section A Mathematics, 2. Algebra: complex numbers (cube roots of unity,
reciprocal, quadrant, Euler form, locus).

### Notes

Cube roots of unity (practice of the Class 7 rules)
- $1 + \omega + \omega^2 = 0$, so $1 + \omega^2 = -\omega$ and $1 + \omega = -\omega^2$; replace
  pairs of terms by the missing root.
- $\omega^{3n} = 1$, so reduce powers mod 3: $\omega^4 = \omega$, $\omega^8 = \omega^2$, $\omega^6 = 1$.
- If $\alpha, \beta$ are the imaginary cube roots of unity, take $\alpha = \omega = \frac{-1+i\sqrt3}{2}$,
  $\beta = \omega^2 = \frac{-1-i\sqrt3}{2}$; then $\beta^{-1} = \omega$ and $\alpha^{-1} = \omega^2$.
- Factor-out trick: $a\omega + b\omega^2 + c = a\omega + b\omega^2 + c\omega^3 = \omega(a + b\omega + c\omega^2)$.

Reciprocal
- Reciprocal of $(a, b)$ is $\frac{1}{a + ib}$, rationalised with the conjugate of the denominator.

Quadrant of a quotient
- Rationalise; $(x, -y)$ with $x > 0, y > 0$ lies in the 4th quadrant.

Euler form
- $re^{i\theta} = r(\cos\theta + i\sin\theta)$.

Locus
- $\left|\frac{z-1}{z+1}\right| = 1 \Rightarrow |z - 1| = |z + 1|$; put $z = x + iy$, square both moduli:
  $(x-1)^2 = (x+1)^2 \Rightarrow x = 0$, the imaginary axis (a straight line).

### Questions

Q1 [t=01:55] [CLASS] Value of $(1 - \omega + \omega^2)^4 (1 + \omega - \omega^2)^4 = ?$
Answer: $16 \times 16 = 256$
Worked: $1 + \omega^2 = -\omega$ and $1 + \omega = -\omega^2$:
$(-\omega - \omega)^4(-\omega^2 - \omega^2)^4 = (-2\omega)^4(-2\omega^2)^4 = 16\omega^4 \cdot 16\omega^8 = 256\,\omega^{12} = 256$.

Q2 [t=01:55] [CLASS] $\frac{a + b\omega + c\omega^2}{a\omega + b\omega^2 + c} = ?$
Answer: $\omega^2$
Worked: write $c = c\omega^3$; denominator $= \omega(a + b\omega + c\omega^2)$, so the ratio is
$\frac1\omega = \omega^2$.

Q3 [t=03:16] [CLASS] $(1 + \omega)(1 + \omega^2)(1 + \omega^4)(1 + \omega^8) = ?$
Answer: $1$
Worked: $\omega^4 = \omega$, $\omega^8 = \omega^2$, so it is $[(1+\omega)(1+\omega^2)]^2 = [(-\omega^2)(-\omega)]^2$;
board: $-\omega^2\cdot(-\omega)\cdot(1+\omega)(1+\omega^2) = \omega^3\cdot(-\omega^2)\cdot(-\omega) = 1$.
(The teacher first wrote $= \omega^2$ and corrected it on the board to $1$; 1 is right.)

Q4 [t=03:16] [CLASS] $(2 - \omega + 2\omega^2)(2 + 2\omega - \omega^2) = ?$
Answer: $9$
Worked: $2 + 2\omega^2 = -2\omega$, $2 + 2\omega = -2\omega^2$: $(-2\omega - \omega)(-2\omega^2 - \omega^2) = (-3\omega)(-3\omega^2) = 9\omega^3 = 9$.

Q5 [t=09:48] [CLASS] Reciprocal of $(3, 1)$ is:
Answer: $\frac{3}{10} - \frac{1}{10} i$
Worked: $\frac{1}{3+i}\cdot\frac{3-i}{3-i} = \frac{3-i}{10}$.

Q6 [t=10:18] [CLASS] If $\alpha, \beta$ are the imaginary cube roots of 1, then
(i) $\alpha\beta^{-1} + \beta\alpha^{-1} + 2 = ?$ (ii) $\alpha^2 + \beta^2 - \alpha\beta = ?$
Answer: (i) $1$; (ii) $-2$
Worked: (i) $\alpha\cdot\alpha + \beta\cdot\beta + 2 = \omega^2 + \omega^4 + 2 = (\omega^2 + \omega + 1) + 1 = 1$.
(ii) $\omega^2 + \omega^4 - \omega\cdot\omega^2 = \omega^2 + \omega - 1 = -1 - 1 = -2$.

Q7 [t=12:56] [CLASS] $\left(-\frac12 - \frac{i\sqrt3}{2}\right)^{66} = ?$
Answer: $1$
Worked: $\frac{-1-i\sqrt3}{2} = \omega^2$; $(\omega^2)^{66} = 1$.

Q8 [t=12:56] [CLASS] $z = \frac{2+3i}{2+5i}$ lies in which quadrant?
Answer: 4th quadrant
Worked: $\frac{2+3i}{2+5i}\cdot\frac{2-5i}{2-5i} = \frac{4 - 10i + 6i + 15}{4 + 25} = \frac{19 - 4i}{29}$, of the form $(x, -y)$.

Q9 [t=20:00] [CLASS] With $\alpha = \frac{-1+i\sqrt3}{2}$, $\beta = \frac{-1-i\sqrt3}{2}$: $\alpha^4 + \alpha^2\beta^2 + \beta^4 = ?$
Answer: $0$
Worked: $\alpha = \omega$, $\beta = \omega^2$: $\omega^4 + \omega^2\cdot\omega^4 + \omega^8 = \omega^4 + \omega^6 + \omega^8 = \omega + 1 + \omega^2 = 0$.
(The teacher first wrote $\omega^2\cdot\omega^2$ for $\alpha^2\beta^2$ and corrected it to $\omega^2\cdot\omega^4$.)

Q10 [t=21:48] [CLASS] Value of $2e^{i3\pi/4}$.
Answer (mine): $-\sqrt2 + i\sqrt2$
Worked: board stops at $2\left[\cos\frac{3\pi}{4} + i\sin\frac{3\pi}{4}\right]$; $\cos\frac{3\pi}4 = -\frac{1}{\sqrt2}$, $\sin\frac{3\pi}4 = \frac{1}{\sqrt2}$.

Q11 [t=22:24] [CLASS] $\left|\frac{z-1}{z+1}\right| = 1$ represents:
Answer: $x = 0$, the imaginary axis (a straight line)
Worked: $|x + iy - 1| = |x + iy + 1| \Rightarrow \sqrt{(x-1)^2 + y^2} = \sqrt{(x+1)^2 + y^2} \Rightarrow -2x = 2x \Rightarrow x = 0$.


## Class 9: Permutation and combination, basic principle of counting (https://www.youtube.com/watch?v=rSlrmjvWF0U)

**Syllabus topic**: Section A Mathematics, 2. Algebra: permutation and combination (fundamental
principle of counting, digit-formation problems).

### Notes

Basic principle of counting
- Counting means FORMATION or CREATION of an object. Board picture: a rectangle $R$ split into
  parts $A$, $B$, $C$ that can be filled in 4, 5 and 6 ways; the parts are filled one after the other.
- Components of counting: (1) object (totality); (2) partition (the places to fill); (3) repetition
  of options in partitions (allowed or not); (4) restriction in partitions.
- Example: three-digit numbers from $0,1,2,3,4$ with distinct digits. Object: number; partition: 3
  (H, T, U); repetition: no; restriction: yes, 0 cannot be used in the hundreds place.
- Important: first work at the partitions that have restrictions. Otherwise any partition may be
  filled first.
- When two partitions have the same restriction (e.g. both ends must be vowels), fill those first,
  in either order.
- When restrictions are nested (e.g. $\{0\} \subset \{0,2,4\}$), fill the place with more
  restrictions first, then the place with fewer, then the free places.
- Total minus complement: number wanted $=$ total $-$ number of the complementary case
  (e.g. even $=$ total $-$ odd; divisible by 5 $=$ total $-$ not divisible by 5).
- Notation used: "NO: $\{\dots\}$" under a place lists the digits not allowed there.

### Questions

Q1 [t=03:30] [CLASS] How many three-digit numbers can be formed from the integers $0,1,2,3,4$ if each
number has distinct digits?
Answer (mine): $48$
Worked: the slide only analyses the components (hundreds place cannot be 0). Hundreds: 4 choices,
tens: 4, units: 3, so $4 \times 4 \times 3 = 48$.

Q2 [t=05:20] [CLASS] How many three-digit numbers can be formed from the integers $1,2,3,4$ if each
number has distinct digits?
a) 6 b) 12 c) 18 d) 24
Answer: d) 24
Worked: no restriction, no repetition: $4 \times 3 \times 2 = 24$.

Q3 [t=08:35] [CLASS] How many numbers between 300 and 600 (both inclusive) can be formed from the
integers $0,1,2,3,4,5,6,7,8$?
a) 324 b) 224 c) 512 d) 256
Answer: a) 324, for the question as the teacher edited it (upper limit changed to 699 by
writing "99" over "600").
Worked: repetition allowed. Hundreds digit in $\{3,4,5,6\}$ (not $\{0,1,2,7,8\}$): $4 \times 9 \times 9 = 324$.
As printed (300 to 600 inclusive) the count is 244, which is not an option; the teacher's edit to
699 is needed for the key. Checked by enumeration.

Q4 [t=10:55] [CLASS] How many different words can be formed from the letters of the word MONDAY,
using all the letters at a time and each letter once, if each word begins and ends with a vowel?
a) 24 b) 48 c) 72 d) 96
Answer: b) 48
Worked: first and last places cannot be $\{M,N,D,Y\}$: $2 \times 4 \times 3 \times 2 \times 1 \times 1 = 48$.

Q5 [t=14:00] [CLASS] How many odd numbers of 4 digits can be formed from the integers $0,1,2,3,4$?
a) 72 b) 200 c) 128 d) 96
Answer: b) 200
Worked: repetition allowed. Units not in $\{0,2,4\}$: 2 choices; thousands not 0: 4; hundreds and
tens: 5 each: $4 \times 5 \times 5 \times 2 = 200$. (Slide numbering skips 4.)

Q6 [t=17:30] [CLASS] How many numbers of 5 digits divisible by 5 with distinct figures can be formed
from the integers $0,2,3,4,5$?
a) 96 b) 54 c) 42 d) 72
Answer: c) 42
Worked: restrictions: first place not 0, unit place not $\{2,3,4\}$; the sets are not nested, so use
total $-$ complement: total five-digit numbers $4 \times 4! = 96$, minus those ending in 2, 3 or 4
($3 \times 3 \times 3! = 54$): $96 - 54 = 42$. Board shows "$= 42$".

Q7 [t=21:30] [CLASS] How many even numbers of 4 digits can be formed from $0,1,2,3,4,5$?
Answer (mine): $540$
Worked: total $-$ odd $= 5 \times 6 \times 6 \times 6 - 5 \times 6 \times 6 \times 3 = 1080 - 540 = 540$
(repetition allowed, as on the board). The video ends at "$= 1080 -$".

## Class 10: Permutation and combination, counting with ranges and repetition (https://www.youtube.com/watch?v=wuaKlg7yHMU)

**Syllabus topic**: Section A Mathematics, 2. Algebra: permutation and combination (fundamental
principle, arrangements with repetition).

### Notes

- Numbers in a range: split by number of digits. "Between 300 and 5000" $=$ (3-digit numbers
  $> 300$) $+$ (4-digit numbers $< 5000$).
- Remember: no addition between partitions (places are multiplied) and no multiplication between
  totalities (cases with different numbers of digits are added).
- "Less than" and "between" mean an open interval $(\ ,\ )$: the end points are excluded.
- $n$ different objects filled in $r$ places with repetition: $n \times n \times \dots \times n = n^r$.
- At most $r$ places with repetition: $n + n^2 + \dots + n^r = \frac{n(n^r - 1)}{n - 1}$, using the
  geometric series sum $S_n = \frac{a(R^n - 1)}{R - 1}$.
- Receiver-object problems: the object moves, the receiver is fixed. Each object chooses a receiver,
  so the number of ways is $(\text{receivers})^{\text{objects}} = R^O$.

### Questions

Q1 [t=01:00] [CLASS] How many numbers between 300 and 5000 can be formed from the integers
$0,1,2,4,5,6,8$ if repetition of digits is allowed?
a) 240 b) 196 c) 1029 d) 1225
Answer: d) 1225
Worked: 3-digit: hundreds not in $\{0,1,2\}$: $4 \times 7 \times 7 = 196$; 4-digit: thousands not in
$\{0,5,6,8\}$: $3 \times 7 \times 7 \times 7 = 1029$; $196 + 1029 = 1225$.
Note: the teacher later wrote "$1225 - 1 = 1224$" beside option d; no reason is visible on screen.
1225 is right: 300 cannot be formed (no digit 3) and 5000 is excluded by the thousands restriction,
so nothing has to be subtracted. Checked by enumeration.

Q2 [t=08:30] [CLASS] How many numbers less than 700 can be formed from the integers $0,1,2,7,8,9$?
a) 36 b) 54 c) 72 d) 108
Answer: d) 108
Worked: repetition allowed (as on the board). One-digit: 6 (0 counted); two-digit: $5 \times 6 = 30$;
three-digit: hundreds not in $\{0,7,8,9\}$: $2 \times 6 \times 6 = 72$; $6 + 30 + 72 = 108$.

Q3 [t=13:30] [CLASS] The phrase "less than" or the word "between" indicates which interval?
a) $[\ ]$ b) $(\ )$ c) $[\ )$ d) $(\ ]$ [option brackets partly illegible]
Answer: b) open interval $(\ )$
Worked: "less than 3" is $(-\infty, 3)$; "between 300 and 5000" is $(300, 5000)$.

Q4 [t=16:00] [CLASS] In how many ways can $n$ different objects be filled in $r$ places with
repetition?
a) $r \cdot n$ b) $r + n$ c) $n^r$ d) $r^n$
Answer: c) $n^r$
Worked: each of the $r$ places has $n$ choices.

Q5 [t=19:30] [CLASS] In how many ways can $n$ different objects be filled in at most $r$ places with
repetition?
a) $r \cdot n^r$ b) $\frac{r(r^n - 1)}{r - 1}$ c) $\frac{n(n^r - 1)}{r - 1}$ d) $\frac{n(n^r - 1)}{n - 1}$
Answer: d) $\frac{n(n^r - 1)}{n - 1}$
Worked: 1 place or 2 places or ... or $r$ places: $n + n^2 + \dots + n^r$, a GP with $a = n$, $R = n$.

Q6 [t=23:30] [CLASS] In how many ways can 4 rings be worn in 5 fingers?
a) $5 \times 4$ b) $5 + 4$ c) $5^4$ d) $4^5$
Answer: c) $5^4$
Worked: rings are objects (move), fingers are receivers (fixed); each ring has 5 choices:
$5 \times 5 \times 5 \times 5 = 5^4 = R^O$.

## Class 11: Permutation and combination, permutation formulas (https://www.youtube.com/watch?v=hH7VjBdmkYo)

**Syllabus topic**: Section A Mathematics, 2. Algebra: permutation and combination (permutations of
distinct and alike objects, circular permutations, restricted permutations).

### Notes

Permutation
- Permutations are arrangements: different placements of the objects producing different looks.
  Placement: structure obtained by changing the position of objects.
- Example $1, 1, 2$: swapping the two 1s gives the same look (no new arrangement, no new
  permutation); $1, 2, 1$ gives a different look (a new permutation).
- Each permutation of objects is an ordered set.
- $n$ identical objects in a row have only 1 arrangement. Taking none of $n$ things: 1 arrangement
  ($0! = 1$).

Permutation formulas
1. All objects distinct, $n$ things taken $r$ at a time in a row: $P(n, r) = \frac{n!}{(n-r)!}
   = n(n-1)(n-2)\cdots(n-r+1)$ (e.g. $\frac{8!}{3!} = 8\cdot7\cdot6\cdot5\cdot4$,
   $\frac{10!}{6!} = 10\cdot9\cdot8\cdot7$).
2. All distinct, all at a time: $P(n, n) = n!$. Also $P(n, n-1) = n!$.
3. Some alike: $n$ things, $p$ alike of one kind, $q$ of a second kind, $r$ of a third kind, rest
   distinct: $\frac{n!}{p!\,q!\,r!}$ (alike objects decrease the number of looks).
4. Circular permutations:
   (a) $n$ distinct things taken $r$ at a time, clockwise and anticlockwise different: $\frac{P(n,r)}{r}$;
   (b) same, clockwise and anticlockwise not different: $\frac{P(n,r)}{2r}$ (semi-circular);
   (c) all at a time, clockwise and anticlockwise different: $\frac{P(n,n)}{n} = (n-1)!$;
   (d) all at a time, clockwise and anticlockwise not different (semi-circular, e.g. necklace):
   $\frac{P(n,n)}{2n} = \frac12 (n-1)!$.
- Some objects never included: discard the $q$ never-included objects and arrange the rest in the
  stated places: row $P(n-q, r)$; circle $\frac{P(n-q, r)}{r}$.

### Questions

Q1 [t=06:35] [CLASS] In how many ways can 5 identical birthday candles be arranged in a row on the
table?
a) $4!$ b) $5!$ c) 5 d) 1
Answer: d) 1
Worked: identical objects give only one look.

Q2 [t=07:30] [CLASS] What will be the arrangements of $n$ different things in a row taking none of
them at a time?
a) 0 b) $\infty$ c) 1 d) $n$
Answer: c) 1
Worked: the empty arrangement is one look; $0! = 1$.

Q3 [t=16:00] [CLASS] Number of permutations of $n$ distinct objects in a row taken $r$ at a time is:
a) $n(n-1)(n-2)\cdots(n-r-1)$ b) $n(n-1)(n-2)\cdots(n+r-1)$ c) $n(n-1)(n-2)\cdots(n-r+1)$
d) $n(n-1)(n-2)\cdots(n+r+1)$
Answer: c)
Worked: $P(n,r) = \frac{n!}{(n-r)!}$; e.g. $\frac{10!}{6!} = 10\cdot9\cdot8\cdot7$ has 4 factors, the last
being $10 - 4 + 1$.

Q4 [t=19:30] [CLASS] Number of permutations of $n$ distinct objects in a row leaving one at a time is:
a) $(n-1)!$ b) $n!$ c) $\frac{n!}{(n-1)!}$ d) $\frac12 (n-1)!$
Answer: b) $n!$
Worked: $P(n, n-1) = \frac{n!}{[n-(n-1)]!} = n!$.

Q5 [t=22:00] [CLASS] In how many ways can $n$ distinct objects be arranged in a row taking $r$ at a
time if $q$ particular objects ($q < r < n$) are never included?
a) $P(n-q, r-q)$ b) $P(n-q, r)$ c) $P(n, r-q)$ d) $P(n-q, r+q)$
Answer: b) $P(n-q, r)$; if "row" is replaced by "circle": $\frac{P(n-q, r)}{r}$.
Worked: work with $n - q$ objects and fill all $r$ places.
(Slide 5 is not shown in this video.)

## Class 12: Permutation and combination, restricted permutations (https://www.youtube.com/watch?v=F5umir7UmAU)

**Syllabus topic**: Section A Mathematics, 2. Algebra: permutation and combination (restricted
permutations: always included, fixed positions, together, never together).

### Notes

- Some objects always included (row, distinct objects): first arrange the $q$ always-included
  objects in the stated places, then the remaining objects in the remaining places, and multiply:
  $P(r, q)\cdot P(n-q, r-q)$.
- Some objects at fixed positions (row): arrange objects at the fixed places first, then the rest.
  Total $=$ (permutations at fixed places) $\times$ (permutations at remaining places).
- Fixed positions with restrictions: fixed places first, then restricted places, then the remaining
  places; multiply.
- Some objects always together: make a group of the always-together objects, count it as one object
  and arrange it with the remaining objects; then arrange inside the group; multiply.
  Row: $(m+1)!\cdot k!$ for $m$ others and a group of $k$; circle: $m!\cdot k!$ (general forms mine,
  from the worked example).
- Some objects never together: first arrange the other objects, then place the never-together
  objects in the gaps between them and at the extreme ends (row); multiply.
  Row with $m$ others and $k$ separated objects: $m!\cdot P(m+1, k)$; circle: $(m-1)!\cdot P(m, k)$
  (general forms mine, from the worked example).

### Questions

Q1 [t=01:00] [CLASS] In how many ways can $n$ distinct objects be arranged in a row taking $r$ at a
time if $q$ particular objects ($q < r < n$) are always included?
a) $P(n-q, r-q)$ b) $q\cdot P(n-q, r-q)$ c) $q!\,P(n, r-q)$ d) $P(r, q)\cdot P(n-q, r-q)$
Answer: d)
Worked: numerical example on the board: $n = 15$, $r = 7$, $q = 3$:
$P(7, 3)\times P(15-3, 7-3) = 210 \times 11880 = 2494800$ (product mine, checked).

Q2 [t=05:30] [CLASS] In how many ways can the letters of the word NECTAR be arranged in a row if each
arrangement begins with C and ends at N?
a) 12 b) 24 c) 36 d) 72
Answer: b) 24
Worked: C and N fixed: 1 way; E, T, A, R in the 4 remaining places: $1 \times 4! = 24$.

Q3 [t=10:30] [CLASS] In how many ways can the digits $1,2,3,4,5,6$ be arranged in a row if each
arrangement begins with 2 and does not end at 4?
a) 24 b) 48 c) 96 d) 120
Answer: c) 96
Worked: fixed $\times$ restriction $\times$ remaining $= 1 \times P(4,1) \times P(4,4) = 1 \times 4 \times 4! = 96$.

Q4 [t=16:00] [CLASS] In how many ways can 6 men and 3 women be arranged in a row if all women occur
together?
a) $6!\,3!$ b) $7!\,3!$ c) $6!\,2!$ d) $9!$
Answer: b) $7!\,3!$; in a circle: $(7-1)!\times 3! = 6!\,3!$ (board ends "$= 6! \times 3$", last
symbol partly illegible; $6!\,3! = 4320$ checked by enumeration).
Worked: $M_1 \dots M_6$ and the block $(W_1W_2W_3)$ are 7 objects: $7!$; women inside the block: $3!$.

Q5 [t=21:00] [CLASS] In how many ways can the letters of the word TRIANGLE be arranged in a row if
vowels are never together?
a) $5!\times P(5,3)$ b) $5!\times P(6,3)$ c) $4!\times P(5,3)$ d) $8!\times P(8,3)$
Answer: b) $5!\times P(6,3)$; in a circle: $4!\times P(5,3)$ (printed on the slide).
Worked: vowels I, A, E; consonants T, R, N, G, L arranged in $5!$ ways, making 6 gaps (including
both ends) for the 3 vowels: $P(6,3)$. Both answers checked by enumeration (14400 and 1440).
(Slides 9, 11 and 14 to 17 are not shown in this video.)

## Class 13: Permutation and combination, combinations (https://www.youtube.com/watch?v=FvtanhdwRS8)

**Syllabus topic**: Section A Mathematics, 2. Algebra: permutation and combination (combinations,
complementary combinations, Pascal's rule, geometry counting, selection with conditions).

### Notes

Combination
- Permutation without looks (without arrangement) is combination: each different group or selection,
  regardless of the order of placement, is a combination. $ABC, ACB, BAC, \dots$ are 6 permutations
  but one combination $\{A, B, C\}$.
- $C(n, r) = \frac{P(n, r)}{r!}$ ($r \le n$); common formula $C(n, r) = \frac{n!}{(n-r)!\,r!}$.
- Facts used: $P(r, r) = r!$, $P(r, r-1) = r!$, so $P(r, r) = P(r, r-1)$.
- Never included: $C(n - q, r)$. Never and always included together: $C(n - \text{never} - \text{always},\ r - \text{always})$.
- Complementary combinations: $C(n, r) = C(n, n - r)$. If $C(n, r) = C(n, r')$ then $r = r'$ or
  $r + r' = n$ (e.g. $C(12, r) = C(12, 5)$ gives $r = 5$ or $r = 7$).
- Pascal's rule: $C(n, r) + C(n, r+1) = C(n+1, r+1)$: increase $n$ by 1 and take the greater of the
  two lower entries.
- Process of combination, single attempt: from a mass of $n$, decide how many ($r$) are needed to
  complete the task or object; then there are $C(n, r)$ combinations.
- Diagonals of a polygon with $n$ vertices: $\frac{n}{2}(n - 3)$ (triangle 0, quadrilateral 2).

### Questions

Q1 [t=00:48] [CLASS] Combination of $n$ different things taking $r$ at a time is:
a) $\frac{P(n,r)}{r}$ b) $\frac{P(n,r)}{(r-1)!}$ c) $\frac{P(n,r)}{P(r, r-1)}$ d) $\frac{P(n,r)}{P(n-1, r-1)}$
Answer: c)
Worked: $P(r, r-1) = \frac{r!}{[r - (r-1)]!} = r!$, so c) equals $\frac{P(n,r)}{r!}$.

Q2 [t=01:03] [CLASS] Combination of $n$ different things taken $r$ at a time if $q$ particular objects
($q < r < n$) are never included is:
a) $C(n-q, r-q)$ b) $C(n, r-q)$ c) $C(n-q, r)$ d) $C(n-q, r+q)$
Answer: c) $C(n-q, r)$
Worked: remove the $q$ objects; choose all $r$ from the remaining $n - q$.

Q3 [t=01:45] [CLASS] A football eleven is to be formed from 22 players in a closed camp. In how many
ways can it be done if 2 of them are never included and 3 of them are always included?
a) $C(20, 8)$ b) $C(17, 8)$ c) $C(17, 9)$ d) $C(20, 9)$
Answer: b) and c) (both ticked on the board)
Worked: $C(22 - 2 - 3,\ 11 - 3) = C(17, 8) = C(17, 17 - 8) = C(17, 9) = 24310$.

Q4 [t=06:20] [CLASS] Which of the following reveals the complementary combination?
a) $C(2n-1, \frac n2) = C(2n+1, \frac n2 - 1)$ b) $C(2n-1, n) = C(2n-1, n-1)$
c) $C(2n-1, \frac n2 + 1) = C(2n-1, \frac n2 - 1)$ d) $C(2n-1, \frac n2 + 1) = C(2n+1, \frac n2 - 1)$
Answer: b)
Worked: a) and d) have different upper entries; in b) $n + (n - 1) = 2n - 1$; in c) the lower
entries add to $n \ne 2n - 1$.

Q5 [t=10:00] [CLASS] The value of $C(n-1, r) + C(n-1, r-1)$ is:
a) $C(n, r)$ b) $C(n, r+1)$ c) $C(n-1, r+1)$ d) $C(n-1, r)$
Answer (mine): a) $C(n, r)$
Worked: Pascal's rule with $n - 1$: raise $n - 1$ to $n$ and take the greater lower entry $r$.
The board shows only the rule.

Q6 [t=12:00] [CLASS] If $C(16, 5) - C(15, 5) = C(15, r)$, then $r$ is:
a) 3 b) 4 c) 5 d) 6
Answer: b) 4
Worked: $C(16, 5) = C(15, 5) + C(15, r)$ is Pascal's rule, so $\{5, r\}$ are consecutive with 5 the
greater: $r = 5 - 1 = 4$. ($C(16,5) - C(15,5) = 1365 = C(15,4)$.)

Q7 [t=14:00] [CLASS] There are 10 non-collinear points in a plane. How many triangles can be formed?
a) $C(10, 7)$ b) $C(9, 7)$ c) $C(10, 4)$ d) $C(9, 6)$
Answer: a) $C(10, 7)$
Worked: a triangle needs $r = 3$ points: $C(10, 3) = C(10, 10 - 3) = C(10, 7) = 120$.

Q8 [t=18:00] [CLASS] How many diagonals are there in a polygon with $n$ vertices?
a) $\frac n2 (n-1)$ b) $\frac n2 (n+1)$ c) $\frac n2 (n-3)$ d) $\frac n2 (n+3)$
Answer (mine): c) $\frac n2 (n - 3)$
Worked: the board tests $n = 3$ ($d = 0$) and $n = 4$ ($d = 2$); only c) fits. Also
$C(n, 2) - n = \frac{n(n-3)}{2}$.

Q9 [t=19:50] [CLASS] A polygon has as many sides as its diagonals. Then it is a:
a) Octagon b) Heptagon c) Hexagon d) Pentagon
Answer: d) Pentagon
Worked: $n = \frac n2 (n - 3) \Rightarrow n - 3 = 2 \Rightarrow n = 5$.

Q10 [t=22:30] [CLASS] I have 12 guests of whom 5 are relatives. In how many ways can I invite 5 of them
if I must include at least 3 relatives?
a) 246 b) 245 c) 244 d) 243
Answer (mine): a) 246
Worked: the board splits guests into relatives 5 and non-relatives 7 with cases (3, 2), (4, 1),
(5, 0), then the video ends. $C(5,3)C(7,2) + C(5,4)C(7,1) + C(5,5)C(7,0) = 210 + 35 + 1 = 246$.
(Slide numbers jump, e.g. 9 to 15 and 20 to 32; the skipped slides are not shown in this video.)

## Off-syllabus

- None. All five classes (9 to 13) are on permutation and combination, which is in the syllabus.
