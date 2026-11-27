# Avalon Space IOE MSc maths, group g09a: Statistics and Probability (Class 51)

- Group: g09a
- Classes: Mathematics Class 51 (channel "Avalon Space", course "IOE MSc Entrance Preparation")
- Topics: probability: odds in favour/against, complementary events, addition rule (two and n events), exhaustive events, conditional probability, multiplicative rule
- Source: on-screen slides with handwritten annotations (OpenBoard, Zoom screen share; page-change frames plus periodic frames). Captions not used.
- Videos:
  - Class 51: https://www.youtube.com/watch?v=vlreTsfkmGE

## Class 51: Statistics and Probability: odds, addition rule, conditional probability (https://www.youtube.com/watch?v=vlreTsfkmGE)

Slide questions are numbered 24 to 32 on screen (continuing from the previous class); the on-screen number is given in brackets. None are labelled as old IOE questions.

### Notes

**Odds**
- Odds in favour of $E$: $O_f(E)=\dfrac{\text{no. of cases favourable to }E}{\text{no. of cases not favourable to }E}$ ("yes/no").
- Odds against $E$: $O_A(E)=\dfrac{\text{no. of cases not favourable to }E}{\text{no. of cases favourable to }E}$ ("no/yes").
- Compare $P(E)=\dfrac{\text{no. of cases fav. to }E}{\text{total no. of cases in }S}$, where total = (fav.) + (not fav.).
- So from odds: if $O_f(E)=a/b$ then $P(E)=\dfrac{a}{a+b}$; if $O_A(E)=a/b$ then $P(E)=\dfrac{b}{a+b}$.
- In terms of complements: $O_A(E)=\dfrac{n(\bar E)}{n(E)}=\dfrac{P(\bar E)}{P(E)}$, $O_f(E)=\dfrac{n(E)}{n(\bar E)}=\dfrac{P(E)}{P(\bar E)}$ (divide numerator and denominator by $n(S)$).
- $O_A(E)=1/O_f(E)$ (shown: in Q1, $O_f=63/57$, note $O_A=57/63$).

**Complementary events**
- $\bar E$ (also $E^c$, $E'$) is the complement of $E$ in $S$ iff $E\cup\bar E=S$ and $E\cap\bar E=\phi$.
- $P(E)+P(\bar E)=P(S)=1$, i.e. $P(A)=1-P(A')$.

**Addition rule**
- $P(A\cup B)=P(A)+P(B)-P(A\cap B)$, where $P(A\cap B)$ = probability of simultaneous occurrence of $A$ and $B$ (example on board: $A$ = red card, $B$ = jack, $A\cap B$ = red jack).
- If $A,B$ are mutually exclusive, $A\cap B=\phi$, $P(A\cap B)=0$, so $P(A\cup B)=P(A)+P(B)$.
- Extension: $P(A_1\cup\dots\cup A_n)=P(A_1)+\dots+P(A_n)-P(A_1\cap A_2)-\dots+P(A_1\cap\dots\cap A_n)$ (inclusion-exclusion; board: $n(A\cup B\cup C)=n(A)+n(B)+n(C)-n(A\cap B)-\dots+n(A\cap B\cap C)$).
- For mutually exclusive $A_1,\dots,A_n$: $P(A_1\cup\dots\cup A_n)=\sum P(A_i)$. Board illustration (t=31:00 to 32:10, no stem shown): horses $H_1,H_2,H_3,H_4$ with values $2/3, 3/4, 1/3, 1/2$ written beside them, and $P(H_1\cup H_2\cup H_3\cup H_4)=P(H_1)+P(H_2)+P(H_3)+P(H_4)$. (These four values sum to more than 1, so they cannot all be probabilities of mutually exclusive events; the board gives no context, probably they were odds. Not recorded as a question.)
- Counting multiples (trick used in Q9/Q10): number of multiples of $k$ in $1..N$ is $\lfloor N/k\rfloor$; "divisible by both 3 and 5" = divisible by $\mathrm{lcm}(3,5)=15$.
- Exhaustive events: $A,B,\dots$ are exhaustive when their union is $S$; teacher's test for a set of mutually exclusive and exhaustive events: probabilities sum to 1 (board: $A\cap B=\phi$, $A\cup B=S$).
- Complement of a union: $(A\cup B)'=A'\cap B'$, so $P(\text{neither }A\text{ nor }B)=P(\overline{A\cup B})=1-P(A\cup B)$.

**Conditional probability and multiplicative rule**
- Conditional (dependent) probability: if $A$ occurs after (or within) $B$, the probability of $A$ given $B$ is written $P(A/B)$ (i.e. $P(A\mid B)$).
- $P(A/B)=\dfrac{P(A\cap B)}{P(B)}$, $P(B)\neq 0$.
- Multiplicative rule: $P(A\cap B)=P(AB)=P(B)\,P(A/B)$.
- If $A,B$ are independent: $P(A/B)=P(A)$, hence $P(A\cap B)=P(A)\,P(B)$.

### Questions

Q1 [t=10:04] [CLASS] (slide 24) Three defective bulbs are mixed with seven good ones. Three bulbs are drawn at random. What is the odds in favour of the event of getting exactly one defective bulb in the drawn sample?
a) 63/120 b) 57/120 c) 63/57 d) 57/63
Answer: c) 63/57
Worked: total $=C(10,3)=120$; favourable (1 defective, 2 good) $=C(3,1)C(7,2)=3\cdot 21=63$; $O_f=\dfrac{63}{120-63}=\dfrac{63}{57}$. Note: $O_A=57/63$.

Q2 [t=14:34] [CLASS] (slide 25) Of 15 passengers of an air company, it was informed that 5 passengers use wheel-chair. Three of the passengers were chosen at random for boarding. What is the odd against the event of getting exactly 2 wheel-chair user passengers in the drawn sample?
a) 20/71 b) 20/91 c) 71/20 d) 91/20
Answer: c) 71/20
Worked: total $=C(15,3)=455$; favourable $=C(5,2)C(10,1)=100$; $O_A=\dfrac{455-100}{100}=\dfrac{355}{100}=\dfrac{71}{20}$.

Q3 [t=17:00] [CLASS] (slide 26) If $O_A(E)=\frac45$, then $P(E)=$?
a) 1/5 b) 1/4 c) 4/9 d) 5/9
Answer: d) 5/9
Worked: favourable 5, unfavourable 4: $P(E)=\dfrac{5}{4+5}=\dfrac59$.

Q4 [t=17:00] [CLASS] If $O_f(E)=\frac37$, then $P(E)=$?
Answer: 3/10
Worked: $P(E)=\dfrac{3}{3+7}=\dfrac{3}{10}$.

Q5 [t=18:36] [CLASS] (slide 27) Odds against a man alive till the age of 90 are 14:9. What is the probability that he will be alive till the age of 90?
a) 5/14 b) 9/14 c) 14/23 d) 9/23
Answer: d) 9/23
Worked: $\dfrac{9}{14+9}=\dfrac{9}{23}$.

Q6 [t=18:36] [CLASS] Odds in favour of a horse win a race are 3:5. What is the probability of the horse lose the race?
Answer: 5/8
Worked: $P(\text{lose})=\dfrac{5}{3+5}=\dfrac58$.

Q7 [t=24:52] [CLASS] (slide 28) An event B is said be complementary event of the event A in a sample space S if:
a) $A\cup B=S$ b) $A\cap B=\phi$ c) $A\cup B=S$ and $A\cap B=\phi$ d) $A\cup B=S$ and $A\sim B=\phi$
Answer: c)
Worked: $E\cup\bar E=S$ and $E\cap\bar E=\phi$ (Venn diagram); hence $P(E)+P(\bar E)=1$.

Q8 [t=38:20] [CLASS] (slide 29) A natural number is chosen at random from 1-500. What is the probability that it is divisible by 3 or 5?
a) 0.466 b) 0.532 c) 0.266 d) 0.598
Answer: a) 0.466
Worked: $n(A)=\lfloor 500/3\rfloor=166$, $n(B)=100$, $n(A\cap B)=\lfloor 500/15\rfloor=33$; $P(A\cup B)=\dfrac{166+100-33}{500}=\dfrac{233}{500}=0.466$.

Q9 [t=41:00] [CLASS] From 30 tickets marked with numbers 1-30, one is drawn at random. What is the chance that it is divisible by 3 or 4?
Answer: 1/2
Worked: $\dfrac{10}{30}+\dfrac{7}{30}-\dfrac{2}{30}=\dfrac{15}{30}=\dfrac12$ (both 3 and 4: multiples of 12, i.e. 12, 24).

Q10 [t=45:54] [CLASS] (slide 30) Given that A, B, C, D are the events of a random experiment. On the basis of the probabilities given, which of the following are sets ensuring exhaustive events?
a) P(A)=0.31, P(B)=0.27, P(C)=0.28, P(D)=0.16
b) P(A)=0.38, P(B)=0.16, P(C)=0.11, P(D)=0.35
c) P(A)=0.30, P(B)=0.27, P(C)=0.28, P(D)=0.16
d) P(A)=0.36, P(B)=0.28, P(C)=0.29, P(D)=0.26
Answer: b)
Worked: sums are 1.02, 1.00, 1.01, 1.19; only (b) sums to 1. (Strictly, a sum of 1 identifies mutually exclusive and exhaustive events; the teacher used the sum test.)

Q11 [t=49:00] [CLASS] (slide 31) Two events A and B have probabilities 0.25 and 0.5 respectively. The probability that both A and B occur simultaneously is 0.14. What is the probability that neither A nor B happens?
a) 0.61 b) 0.39 c) 0.89 d) 0.69
Answer: b) 0.39
Worked: $P(A\cup B)=0.25+0.5-0.14=0.61$; $P(\overline{A\cup B})=1-0.61=0.39$. (Also $(A\cup B)'=A'\cap B'$.)

Q12 [t=59:40] [CLASS] A box has 6 red and 7 white balls; two draws without replacement. What is the probability of getting a white ball after a red ball is drawn?
Answer (mine): $P(W/R)=7/12$ (and $P(\text{red then white})=\frac{6}{13}\cdot\frac{7}{12}=\frac{7}{26}$).
Worked: board shows the box (6 red, 7 white), "$P(W/R)$", and the fractions $\frac{6}{13}$ and a circled $\frac{5}{12}$; no final answer written. After a red is drawn, 12 balls remain of which 7 are white, so $P(W/R)=7/12$. The circled $5/12$ would be P(second red | first red); if it was meant as the answer it is wrong, $7/12$ is right. [teacher's final step not shown]

Q13 [t=1:04:36] [CLASS] A die is thrown. A = event of getting a number less than 3 $=\{1,2\}$, B = event of getting odd numbers $=\{1,3,5\}$. Find $P(A/B)$.
Answer: 1/3
Worked: $A\cap B=\{1\}$; $P(A/B)=\dfrac{P(A\cap B)}{P(B)}=\dfrac{1/6}{1/2}=\dfrac13$.

Q14 [t=1:09:50] [CLASS] (slide 32) A couple has 2 children. What is the probability that both the children are boys if it is known that one of the children is a boy?
a) 1/2 b) 1/3 c) 1/4 d) 3/4
Answer: b) 1/3
Worked: $S=\{B_1B_2, B_1G_2, G_1B_2, G_1G_2\}$; $A$ = both boys $=\{B_1B_2\}$; $B$ = one of the children is a boy $=\{B_1B_2,B_1G_2,G_1B_2\}$; $A\cap B=\{B_1B_2\}$; $P(A/B)=\dfrac{1/4}{3/4}=\dfrac13$.

### Syllabus topic
- README item 5, Elementary Statistics and Probability: odds, complementary events, addition rule, exhaustive events, conditional probability, multiplicative rule, independent events. Counting via combinations $C(n,r)$ (item 1 algebra, permutations and combinations) used in Q1 and Q2.

### Off-syllabus
- None.
