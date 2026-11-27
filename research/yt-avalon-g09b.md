# Avalon Space, IOE MSc Entrance Preparation: group g09b (Maths classes 52-53, statistics and probability)

- Group: g09b
- Classes: 52, 53
- Topics: results on independent events, total probability, two-bag transfer and drawing-without-replacement problems; random variables (discrete / continuous), probability mass function, mean (expectation) and variance of a discrete distribution, legitimacy of a pmf (class 52); binomial distribution (pmf, mean $np$, variance $npq$, finding $n,p$) and Poisson distribution as its limit (class 53).
- Channel: Avalon Space (https://www.youtube.com/channel/UCaVvPpO3EuNXD10QzxE_G1g)
- Videos:
  - Class 52: https://www.youtube.com/watch?v=Q6lRU_v2LkQ (1:28:49)
  - Class 53: https://www.youtube.com/watch?v=J2yb-TSzG1Q (1:00:22)
- Source of content: the screen only (Zoom screen-share of an OpenBoard-style whiteboard: typed slides/MCQs plus the teacher's handwriting). Times are MM:SS in the video.

## Class 52: Independent events, total probability, random variables and pmf (https://www.youtube.com/watch?v=Q6lRU_v2LkQ)

Format: typed slides; the teacher annotates in pen. No question on screen carries a year or "old question" label, so all questions are CLASS.

### Notes

**Results on independent events** (slide, 00:30-10:55). If $A$ and $B$ are independent:
1. Both occur: $P(A\cap B)=P(AB)=P(A)\,P(B)$.
2. Neither occurs: $P(\bar A)\,P(\bar B)$.
3. At least one occurs: $1-P(\bar A)\,P(\bar B)$.
4. Only $A$ occurs: $P(A)\,P(\bar B)$.
5. Exactly one (only one) occurs: $P(A)\,P(\bar B)+P(\bar A)\,P(B)$.
- Handwritten beside it (03:20): Venn diagram of $A\cap B$; example "red card" and "jack" overlap (red jacks); conditional probability $P(A/B)=\dfrac{P(A\cap B)}{P(B)}$, and for independent events $P(A/B)=P(A)$.

**Total probability** (same slide, item 6). If $A,B,C$ are mutually exclusive and exhaustive events and $E$ is any event in the same sample space:
$$P(E)=P(A)\,P(E/A)+P(B)\,P(E/B)+P(C)\,P(E/C).$$
- Teacher writes $E/A$ also as $E_A$ ("E given A"); illustrated with a population split into adult men / adult women / children (a partition), $E$ = colour-blind.

**Random variable** (31:20-35:35). Let $S$ be the sample space of a random experiment and $\omega\in S$. A rule (function) that associates each $\omega\in S$ with a real number, $X:S\to\mathbb{R}$, $X(\omega)=x_i\in\mathbb{R}$, is a random variable; $X$ takes its values in its range.
- Handwritten: $S=\{\omega_1,\omega_2,\dots,\omega_n\}$, $X$ = rule (function), $X(\omega_1)\to$ a real number, etc.; "unknown from known".
- Examples (slides):
  1. 4 items of a new commodity are examined; $X$ = number of defective items in the sample, $X=\{0,1,2,3,4\}$ (the range). We cannot say which value $X$ takes in a particular trial, but it takes values from this set, so $X$ is a random variable. (Board 38:50: $S=\{D,ND,\dots\}$, rule $X$: number of defectives.)
  2. A target is fired at 7 times; $X$ = number of hits, $X=\{0,1,\dots,7\}$.
  3. Height (ft) of the 48 BE students at Pulchowk: $X\in(5,7)$, values like 5, 5.02, 5.45, ...
  4. Distance (km) between consecutive bus stops on Araniko Highway: $X\in(0.2,3)$.

**Discrete and continuous random variables** (44:20-50:20).
- Discrete: assumes only finitely or countably infinitely many values from a discrete set; on the slide, "only integral values" (e.g. attendance in a month of a class of 48: $X=\{0,15,12,\dots,48\}$; ball-pens sold per day by a stationery shop).
- Continuous: assumes all real values in a given interval (milk produced by a Jersey cow per day in litres; weight of students of a class, e.g. $(2.5,4)$).
- Teacher's rule of thumb (board 54:20): weight / pressure / volume / length / height (measured) $\to$ continuous; quantity (counted) $\to$ discrete.

**Probability mass function** (56:15-63:30). If discrete $X$ takes $x_1,\dots,x_n$ with probabilities $p_1,\dots,p_n$, then $P(X=x_i)=p(x_i)=p_i$, $i=1,\dots,n$, is a pmf provided
(i) $p(x_i)=p_i\ge 0$ for all $i$, and (ii) $\sum_{i=1}^n p(x_i)=\sum_{i=1}^n p_i=1$.
The table of $x_i$ against $p_i$ is called the probability distribution.

**Mean and variance of a discrete distribution** (63:35-65:35).
- $\mu=E(X)=\sum_{i=1}^n p_i x_i=p_1x_1+p_2x_2+\dots+p_nx_n$ (mean = mathematical expectation).
- $\sigma^2=\left(\sum_{i=1}^n x_i^2 p_i\right)-\mu^2$, standard deviation $\sigma=\sqrt{\sigma^2}$.

### Questions

Q1 [t=12:00] [CLASS] In a population 40% are men, 35% are women and 25% children. Of men 10% are colour-blind, of women 15% are colour-blind and of children 5% are colour-blind. If a person is randomly chosen, what is the probability that he/she is colour-blind?
Answer: $0.105$
Worked: $A,B,C$ = man, woman, child; $E$ = colour-blind; $P(E/A)=0.1$, $P(E/B)=0.15$, $P(E/C)=0.05$. Total probability: $P(E)=0.4(0.1)+0.35(0.15)+0.25(0.05)=0.04+0.0525+0.0125=0.105$ (checked with sympy: 21/200).

Q2 [t=19:35] [CLASS] (slide "6.") There are two bags: one containing 4 white and 2 black balls, the second containing 5 white and 4 black balls. Two balls are transferred from the first bag to the second and then one ball is taken from the second bag. What is the probability that it is a white ball?
a) 19/33 b) 17/33 c) 15/33 d) 13/33
Answer: a) $19/33$ (teacher ticks a)
Worked: second bag then has 11 balls. Case I (both transferred white): $\frac{C(4,2)}{C(6,2)}\cdot\frac{7}{11}$; Case II (1 white, 1 black): $\frac{C(4,1)C(2,1)}{C(6,2)}\cdot\frac{6}{11}$; Case III (both black): $\frac{C(2,2)}{C(6,2)}\cdot\frac{5}{11}$. Sum $=\frac{42+48+5}{165}=\frac{95}{165}=\frac{19}{33}$ (sympy-checked).

Q3 [t=26:35] [CLASS] (slide "10.", marked "imp") A bag contains 5 white and 3 black balls. Four balls are successively drawn without replacement. What is the probability that they are alternately of different colours?
a) 1/7 b) 2/7 c) 3/7 d) 4/7
Answer: a) $1/7$
Worked: $P(W_1B_2W_3B_4)+P(B_1W_2B_3W_4)=\frac58\cdot\frac37\cdot\frac46\cdot\frac25+\frac38\cdot\frac57\cdot\frac26\cdot\frac45=\frac1{14}+\frac1{14}=\frac17$ (sympy-checked).

Q4 [t=54:20] [CLASS] Identify the following as discrete or continuous random variables, with reasons: a) increase in length of life attained by cancer patients as a result of surgery; b) quantity of writing pads sold by a stationery store per day during a month; c) blood pressure (lower end) of IOE students measured in the last medical camp; d) the applications registered for commercial loans during the first fifteen days of September at NABIL bank; e) the attendance of students in the first period of a day's class in various engineering units.
Answer (mine; teacher discussed orally, only the measured-vs-counted rule is on screen): a) continuous (time, measured); b) discrete (count); c) continuous (pressure, measured); d) discrete (number of applications); e) discrete (count).

Q5 [t=65:40] [CLASS] (Numerical 1) 3 defective bulbs are mixed with 7 good ones. Find the probability distribution of the number of defective bulbs if 3 bulbs are drawn at random. Also find the mean (mathematical expectation) and variance of the distribution.
Answer: $P(X=0,1,2,3)=\frac7{24},\frac{21}{40},\frac7{40},\frac1{120}$; $\mu=0.9$; $\sigma^2=0.49$ ($\sigma=0.7$)
Worked: $P(X=k)=\frac{C(7,3-k)\,C(3,k)}{C(10,3)}$. Slide's $P(X=1)$ numerator printed as "$C(2)\times C(3,1)$", teacher corrects to $C(7,2)\times C(3,1)$. $\mu=0+\frac{21}{40}+\frac{14}{40}+\frac{3}{120}=\frac{36}{40}=0.9$; $\sum x_i^2p_i=\frac{21}{40}+\frac{28}{40}+\frac{9}{120}=1.3$, $\sigma^2=1.3-0.81=0.49$ (sympy-checked).

Q6 [t=73:40] [CLASS] (Numerical 2, marked "most imp") A random variable $X$ has pmf

| $X$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| $P(X)$ | 0 | $k$ | $2k$ | $2k$ | $3k$ | $k^2$ | $2k^2$ | $7k^2+k$ |

Find (i) $P(X\ge 6)$ (ii) $P(2<X<6)$ (iii) $P(X\le 5)$ (iv) $P(\text{at least one})$.
Answer: $k=1/10$; (i) 0.19 (ii) 0.51 (iii) 0.81 (iv) 1
Worked: $\sum P=10k^2+9k=1\Rightarrow k=-1$ or $1/10$; take $k=1/10$. (i) $9k^2+k=0.19$; (ii) $P(3)+P(4)+P(5)=k^2+5k=0.51$; (iii) $k^2+8k=0.81$, or $1-P(X\ge6)=1-0.19$ (teacher's shortcut); (iv) $P(X\ge1)=1-P(X=0)=1-0=1$. Teacher also notes $P(\text{at most }6)=1-P(X=7)$ and $P(\text{at most }1)=P(X=0)+P(X=1)$. All sympy-checked.

Q7 [t=79:25] [CLASS] (Numerical 3) Check which of the following is legitimate for a pmf and explain: a) $f(x)=\frac{x}{5}$, $0\le x\le 5$ (what happens if $x=0,1,4$?); b) $f(x)=\frac{5-x^2}{6}$, $0\le x\le 3$; c) $f(x)=\frac{x}{6}$, $0\le x\le 3$.
Answer: c) is legitimate (teacher circles c). a) not legitimate on $\{0,\dots,5\}$ since $\sum f=3\ne1$, but legitimate on $x\in\{0,1,4\}$ ($0+\frac15+\frac45=1$). b) (mine) not legitimate: $f(3)=-\frac23<0$ although $\sum f=1$.
Worked: c) $\frac06+\frac16+\frac26+\frac36=1$ and all $\ge0$. Teacher starts the mean of c): $0\cdot\frac06+1\cdot\frac16+2\cdot\frac26+3\cdot\frac36$ $(=\frac73$, mine, sympy-checked$)$.

### Syllabus topic
- Section A Mathematics 5, Elementary Statistics and Probability: independent events, total probability, random variables, pmf, mean and variance of discrete distributions.

### Off-syllabus
- None.

## Class 53: Binomial and Poisson distributions (https://www.youtube.com/watch?v=J2yb-TSzG1Q)

Format: typed slides with worked solutions; teacher annotates in pen. Several slide solutions end in "=???" (left for students). No question on screen carries a year or "old question" label, so all questions are CLASS.

### Notes

**Binomial distribution** (slide "Discrete Theoretical Distributions, A. Binomial Distribution", 00:20-08:00)
- $n$ independent trials; $X$ = number of successes; $p$ = probability of success in a single trial, $q$ = probability of failure, $p+q=1$. Probability of exactly $r$ successes (the pmf):
$$P(X=r)=C(n,r)\,p^r q^{n-r},\quad r=0,1,\dots,n$$
  (terms of the expansion of $(p+q)^n$, written beside it).
- Mean $\mu=np$, variance $\sigma^2=npq$, standard deviation $\sigma=\sqrt{npq}$.
- When to use it (slide + board, 08:05): number of trials finite and the probability of success (and failure) "not too low", i.e. moderate; board: "$n$ = moderate (not too high, not too less)", "$p\ge 10\%$".
- Shortcut used repeatedly: $P(\text{at least one})=P(X>0)=1-P(X=0)$, since $P(0)+P(1)+\dots+P(n)=1$; similarly $P(X\ge3)=1-[P(0)+P(1)+P(2)]$.
- To "determine the binomial distribution" means to find $n,p,q$ (from $np=\mu$, $npq=\sigma^2$, so $q=\sigma^2/\mu$).

**Poisson distribution** (slides, 38:00-55:15)
- Named after the French mathematician Simeon Denis Poisson. The binomial pmf is impractical when $p$ is very small and $n$ is large or unknown (board: e.g. $C(100,15)$, $0.3\,(0.01)^{10}\to0$; "$p<10\%$").
- Poisson conditions imposed on the binomial: (i) $p\to0$, (ii) $n\to\infty$, (iii) $np$ remains finite, $np=m$. The limiting form of the binomial pmf is
$$P(X=r)=\frac{e^{-m}m^r}{r!},\quad r=0,1,2,\dots,\qquad m=np.$$
- Mean and variance: $\mu=np=m$ and $\sigma^2=np=m$ (mean = variance). Board reason: $\sigma^2=npq$ and $p\to0\Rightarrow q\to1$.
- Temporal distributions: events occurring in equal intervals of time; spatial distributions: events occurring in intervals of equal length.
- Examples of Poisson variates (slide): (i) telephone calls received at a switchboard per minute during a certain hour of the day; (ii) deaths due to heart attack per day in a city hospital over a year; (iii) parrot-coloured cars passing a busy corner per minute during part of the day; (iv) print mistakes per page in a book of, say, 1000 pages; (v) defective pieces in a packing of pins, blades, bulbs etc. made by a factory. Counter-example on the board: "getting exactly 5 heads in 10 tosses", $p=\frac12$, is binomial, not Poisson.

### Questions

Q1 [t=08:05] [CLASS] A box contains 100 transistors, 20 of which are defective; 10 are selected for inspection. Indicate the probability that a) all 10 are defective, b) at most 2 are defective, c) at least one is defective.
Answer: a) $(1/5)^{10}\approx1.02\times10^{-7}$; b) slide leaves "=???"; Answer (mine): $\approx0.6778$; c) $\frac{5^{10}-4^{10}}{5^{10}}\approx0.8926$
Worked: success = defective; $p=\frac{20}{100}=\frac15$, $q=\frac45$, $n=10$, binomial (finite trials, moderate $p$). a) $C(10,10)(\frac15)^{10}(\frac45)^0$; b) $\sum_{r=0}^{2}C(10,r)(\frac15)^r(\frac45)^{10-r}$; c) $1-P(X=0)=1-(\frac45)^{10}$. All sympy-checked. (The slide treats draws as independent with fixed $p$, i.e. the binomial approximation, as taught.)

Q2 [t=19:15] [CLASS] Probability that a bomb hits the target is $2/9$. Three bombs are enough to destroy the target. If seven bombs are aimed at the target, find the probability that the target will be destroyed.
Answer: slide leaves "=???"; Answer (mine): $\approx0.1883$
Worked: $p=\frac29$, $q=\frac79$, $n=7$; destroyed when $X\ge3$ (slide says "more than 3 successful hits"; corrected: 3 or more, as the slide's own $P(X\ge3)$ uses). $P(X\ge3)=1-\sum_{r=0}^{2}C(7,r)(\frac29)^r(\frac79)^{7-r}$ (sympy-checked).

Q3 [t=23:45] [CLASS] Determine the binomial distribution whose mean is 9 and variance is $9/4$.
Answer: $P(X=r)=C(12,r)\left(\frac34\right)^r\left(\frac14\right)^{12-r}$
Worked: $np=9$, $npq=\frac94\Rightarrow q=\frac14$, $p=\frac34$, $n=12$ (sympy-checked).

Q4 [t=29:15] [CLASS] It is observed that 80% of television viewers watch entertainment channels. What is the probability that at least 80% of the viewers in a random sample of five watch entertainment channels?
Answer (mine): $\approx0.7373$
Worked: $n=5$, $p=0.8$; at least 80% of 5 means $X\ge4$: $C(5,4)(0.8)^4(0.2)+(0.8)^5=0.73728$ (sympy-checked).

Q5 [t=29:15] [CLASS] If on average one ship in 10 is drowned, what is the probability that out of 5 ships at least 4 reach their destination safely?
Answer (mine): $\approx0.9185$
Worked (teacher's setup on board): $q=\frac1{10}$, $p=\frac9{10}$, $n=5$, $X=0,\dots,5$, $P(X\ge4)=P(4)+P(5)=5(0.9)^4(0.1)+(0.9)^5=0.91854$ (sympy-checked).

Q6 [t=29:15] [CLASS] Find the binomial distribution when the sum of its mean and variance for 5 trials is 4.8.
Answer (mine): $P(X=r)=C(5,r)(0.8)^r(0.2)^{5-r}$
Worked: board: $\mu+\sigma^2=4.8$, $n=5$, $np+npq=4.8$, $5p+5p(1-p)=4.8$ ("trial $\to$ quadratic equation"). Then $5p^2-10p+4.8=0\Rightarrow p=0.8$ or $1.2$; $p\le1\Rightarrow p=0.8$, $q=0.2$ (sympy-checked).

Q7 [t=29:15] [CLASS] If the sum and product of the mean and variance of a binomial distribution are 25 and 128 respectively, find it.
Answer (mine): no valid binomial distribution exists with these numbers.
Worked: board sets up $\mu+\sigma^2=25$, $\mu\sigma^2=128$ only. Then $\mu,\sigma^2$ are roots of $t^2-25t+128=0$, $t=\frac{25\pm\sqrt{113}}{2}\approx17.815,\ 7.185$; with $\mu>\sigma^2$: $q\approx0.4033$, $p\approx0.5967$, $n=\mu/p\approx29.86$, not an integer (sympy-checked). The numbers as printed are inconsistent [teacher did not finish it on screen].

Q8 [t=42:30] [CLASS] (handwritten MCQ) The Poisson's conditions in Bernoulli's (binomial) distribution $P(X=r)=C(n,r)p^rq^{n-r}$ are: (options written) $p\to0$, $n\to\infty$, $np$ finite / $p\to\infty$, $n\to0$, $np$ finite.
Answer: $p\to0$, $n\to\infty$, $np$ finite (ticked; the other crossed).

Q9 [t=55:20] [CLASS] (Exercise 1) A manufacturer of cotter-pins knows that 2% of his product is defective. If he sells pins in boxes of 100 and guarantees that not more than 2 pins will be defective, what is the approximate probability that a box selected at random will fail to meet the guaranteed quality?
Answer: $1-5e^{-2}\approx0.323$
Worked: $p=0.02$, $n=100$, $m=np=2$ (finite; $n$ large, $p$ small $\Rightarrow$ Poisson). Fail when $X>2$: $P(X>2)=1-[P(0)+P(1)+P(2)]=1-e^{-2}\left(\frac{2^0}{0!}+\frac{2^1}{1!}+\frac{2^2}{2!}\right)=1-5e^{-2}=0.323$ (sympy-checked).

Q10 [t=55:20] [CLASS] (Exercise 2) 3% of the electric bulbs manufactured by a company are defective. Find the probability that a sample of 200 bulbs will contain (i) no defective bulb (ii) 2 defective bulbs (iii) at most 3 defective bulbs (iv) at least one defective bulb.
Answer (mine): $m=6$; (i) $e^{-6}\approx0.00248$ (ii) $18e^{-6}\approx0.0446$ (iii) $61e^{-6}\approx0.1512$ (iv) $1-e^{-6}\approx0.9975$
Worked: $m=np=200(0.03)=6$; $P(r)=e^{-6}6^r/r!$; (iii) $e^{-6}(1+6+18+36)$ (sympy-checked).

Q11 [t=55:20] [CLASS] (Exercise 3) If $X$ is a Poisson variate such that $P(X=2)=9P(X=4)+90P(X=6)$, find the mean of $X$.
Answer (mine): $m=1$
Worked: $\frac{e^{-m}m^2}{2}=9\frac{e^{-m}m^4}{24}+90\frac{e^{-m}m^6}{720}\Rightarrow 1=\frac34m^2+\frac14m^4\Rightarrow m^4+3m^2-4=0\Rightarrow m^2=1$, $m=1$ (sympy-checked).

### Syllabus topic
- Section A Mathematics 5, Elementary Statistics and Probability: binomial distribution (pmf, mean, variance, parameter determination) and Poisson distribution (limit of binomial, pmf, mean = variance).

### Off-syllabus
- None.
