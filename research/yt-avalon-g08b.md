# Avalon Space, IOE MSc Entrance Preparation: group g08b (Maths classes 49-50, statistics and probability)

- Group: g08b
- Classes: 49, 50
- Topics: elementary probability: random experiment, trial, sample space, events, exhaustive / mutually exclusive events (class 49); mutually exclusive vs independent, classical and frequency definitions, equally likely events, calendar problems, combination-based probability (class 50). Both are conceptual MCQ drills; no statistics (mean, dispersion, etc.) yet.
- Channel: Avalon Space (https://www.youtube.com/channel/UCaVvPpO3EuNXD10QzxE_G1g)
- Videos:
  - Class 49: https://www.youtube.com/watch?v=SzdBvjAwdY8 (55:34)
  - Class 50: https://www.youtube.com/watch?v=OgSiUws7wYU (56:54)
- Source of content: the screen only (Zoom whiteboard: typed MCQ on the right, teacher's handwriting on the left/around). Times are MM:SS in the video.

## Class 49: Probability basics: experiment, trial, sample space, events (https://www.youtube.com/watch?v=SzdBvjAwdY8)

Format: one typed MCQ per Zoom whiteboard page; the teacher ticks the answer and writes explanations beside it.

### Notes

**Probability**
- Probability is the mathematical measure of certainty (and hence of uncertainty) of happening of an event.

**Experiment, trial**
- Experiment: an operation which always produces at least one output (outcome).
- Trial: a single performance of the experiment; e.g. "roll a die 5 times" is one experiment made of 5 trials.
- Experiments are of two kinds:
  - Random: the outcome is unknown, but it comes from a known set of outcomes. E.g. rolling a die: outcome unknown, set $\{1,2,3,4,5,6\}$ known. Measuring the height of a student (somewhere in a known range, e.g. 5.4 ft to 6.3 ft), selecting an item from a lot of good and bad items, selecting a year of a century (2000-2099) that has a given number of Saturdays, are random.
  - Deterministic: the outcome is always known (sure outcome), so $P(\text{sure outcome}) = 1$. Teacher's examples: getting 52 Sundays in a year of a century; immersing blue litmus paper in an acidic solution (it turns red); examining the colours of a rainbow (always VIBGYOR); determining the value of $g$ in a lab ("NOT R", the value is fixed).

**Sample space**
- Sample space $S$ = set of all possible outcomes of a random experiment.
- Die: $S=\{1,2,3,4,5,6\}$. Height: $S=\{x: 5.4 \le x \le 6.3\}$ (continuous).

**Event**
- An event is any subset of the sample space (proper or improper; including $\phi$ and $S$).
- E.g. die: $A$ = getting an even number $=\{2,4,6\} \subset S$, so $A$ is an event. $B$ = getting a number more than 6 $= \{\} = \phi \subset S$, so $B$ is also an event (impossible event).
- Number of events of a sample space with $n(S)=m$ elements $=$ number of subsets $= 2^{m}$. Coin tossed twice: $S=\{HH,HT,TH,TT\}$, $n(S)=4$, number of events $=2^4=16$.

**Exhaustive events and exhaustive cases**
- Events $A_1, A_2, \dots, A_n$ are exhaustive if $A_1\cup A_2\cup\dots\cup A_n = S$. Two events: $A_1\cup A_2 = S$.
- E.g. $S=\{1,\dots,6\}$, $A=\{1,2,3\}$, $B=\{4,5\}$, $C=\{3,4,5,6\}$: $A$ and $C$ are exhaustive; $A,B,C$ are exhaustive ($A\cup B\cup C = S$).
- Exhaustive cases = total number of outcomes of the whole experiment. Elementary sample space (one trial) has $n$ elements; repeating $r$ times gives a compound sample space with $n^{r}$ exhaustive cases.
  - Die twice: $S=\{(1,1),(1,2),\dots,(6,6)\}$, $6^2=36$ cases; three times $6^3=216$. Coin 3 times: $2^3$; 4 coins: $2^4$; die rolled 7 times: $6^7$. ("$m^{\text{repeat}}$".)

**Mutually exclusive events**
- $A_1, A_2$ mutually exclusive iff $A_1\cap A_2=\phi$.
- E.g. $S=\{1,\dots,6\}$, $A=\{1,2,3,4\}$, $B=\{2,5,6\}$, $C=\{5,6\}$: $A\cap B=\{2\}$, so $A,B$ not mutually exclusive; $A\cap C=\phi$, so $A, C$ mutually exclusive.

**Independence vs exclusiveness**
- Two successive draws without replacement are dependent events.
- Mutually exclusive events (with non-zero probabilities) cannot be independent, since $P(A\cap B)=0 \ne P(A)P(B)$.

### Questions

Q1 [t=03:18] [CLASS] The word "Probability" means
a) imaginary indication of happening an event
b) theoretical assumption of happening an event
c) mathematical measure of chance of happening an event
d) hypothetical indicator of uncertainty of happening an event
Answer: c (ticked)
Worked: probability = mathematical measure of certainty (and hence uncertainty).

Q2 [t=04:51] [CLASS] An "experiment" is:
a) a process of performing any work
b) a process which may or may not produce outcomes
c) an operation which always produces at least an output
d) an operation which may or may not affect others in the surrounding
Answer: c (ticked)
Worked: a and b crossed; an experiment must produce an outcome.

Q3 [t=07:42] [CLASS] A trial is:
a) a process which replaces an experiment
b) a single performance during entire experiment
c) a process of selection in any experiment
d) a way of choosing randomly in an experiment.
Answer: b (ticked)
Worked: rolling a die 5 times = one experiment, 5 trials.

Q4 [t=14:06] [CLASS] An experiment is said to be random if:
a) there is an unknown outcome from the unknown set of outcomes
b) there is known outcome from the unknown set of outcomes
c) there is an unknown outcome from the known set of outcomes
d) an irregular outcome from irregular sample
Answer: c (underlined; teacher's note "unknown from a known set of outcomes")
Worked: die: outcome unknown, set $\{1,\dots,6\}$ known.

Q5 [t=17:51] [CLASS] The chance of occurrence of a (printed "an") deterministic event:
a) 1/2 b) always remains fixed c) 1 d) lies between 0 and 1 inclusive
Answer: c (ticked)
Worked: deterministic means sure outcome, $P=1$.

Q6 [t=20:27] [CLASS] Which of the following is not a random experiment?
a) measuring height of each student of a class
b) determining value of "g" in a lab.
c) selecting an item from a production lot containing good and bad items
d) selecting a year containing 5 Saturdays from a years of a century
Answer: b (teacher writes "R" beside a, c, d and "fix ... NOT R" beside b)
Worked: heights vary in a range (5.4-6.3 ft), lot items are G or B, the year is one of 2000-2099: random; $g$ is a fixed value.

Q7 [t=31:15] [CLASS] A sample space of a random experiment is:
a) set of all possible outcomes
b) set of those outcomes which appear in a series of trials.
c) set of all unknown outcomes
d) set of all possible outcomes excluding null and sure events.
Answer: a (ticked)

Q8 [t=36:18] [CLASS] An event in a random experiment is:
a) a proper subset of the sample space
b) an improper subset of the sample space
c) any subset of the sample space
d) a super set of the sample space
Answer: c (ticked)
Worked: $\phi\subset S$ and $S\subseteq S$ are events too; e.g. $\{2,4,6\}$ and $\phi$ for a die.

Q9 [t=40:09] [CLASS] (marked "imp") A coin is flipped twice. The total number of "events" in the sample space is:
a) 4 b) 16 c) 64 d) 256
Answer: b
Worked: $S=\{HH,HT,TH,TT\}$, $n(S)=4$; number of events = number of subsets $=2^4=16$.

Q10 [t=43:18] [CLASS] Two events $A_1$ and $A_2$ are called exhaustive events in the sample space $S$ if
a) $A_1\ne A_2$ b) $A_1\cup A_2=S$ c) $A_1\cap A_2=\phi$ d) $A_1\cap A_2\ne\phi$
Answer: b (ticked)

Q11 [t=49:15] [CLASS] An elementary sample space contains $n$ elements and experiment is carried for $r$ repetitions. Then the number of exhaustive cases of the entire experiment is:
a) $n\times r$ b) $n^r$ c) $r^n$ d) $n+r$
Answer: b (circled)
Worked: die twice $6^2=36$; coin 3 times $2^3=8$.

Q12 [t=53:18] [CLASS] Two events $A_1$ and $A_2$ are called mutually exclusive events in the sample space $S$ if
a) $A_1\ne A_2$ b) $A_1\cup A_2=S$ c) $A_1\cap A_2=\phi$ d) $A_1\cap A_2\ne\phi$
Answer: c (no tick on screen; the teacher's worked example uses $A\cap C=\phi \Rightarrow$ mutually exclusive)

Q13 [t=55:30] [CLASS] Which of the following statements is false?
a) Exhaustive events and exhaustive cases do not reveal the same aspect.
b) Two events $A_1$ and $A_2$ can be mutually exclusive and independent simultaneously.
c) A set of events $A_1,\dots,A_n$ are exhaustive if $A_1\cup\dots\cup A_n=S$.
d) Two successive draws from the sample without replacement of the first become dependent events.
Answer: b. The teacher marks a, c, d "T" (true) before the video ends and marks b "F" at the start of class 50 (see class 50 Q1).
Worked: if $P(A),P(B)>0$ and $A\cap B=\phi$ then $P(A\cap B)=0\ne P(A)P(B)$.

### Syllabus topic
- Mathematics B, item 5: Elementary Statistics and Probability (basic terms of probability).

## Class 50: Probability: mutually exclusive vs independent, classical and frequency definitions, counting problems (https://www.youtube.com/watch?v=OgSiUws7wYU)

Format: same Zoom whiteboard MCQ deck, continuing from Q13 of class 49 (the deck numbering continues; questions below are renumbered Q1.. for this class, deck number in brackets).

### Notes

**Mutually exclusive vs independent (finishing deck Q13)**
- Mutually exclusive belongs to a single trial: occurrence of one completely bars the occurrence of the other(s), $A\cap C=\phi$. Die: $S=\{1,\dots,6\}$, $A$ = even $=\{2,4,6\}$, $B$ = number between 2 and 6 $=\{3,4,5\}$, $C$ = odd $=\{1,3,5\}$; $A$ and $C$ are mutually exclusive.
- Independence belongs to multiple trials: (i) roll a die, (ii) toss a coin; $A$ = perfect square $=\{1,4\}$, $B$ = head $=\{H\}$; the outcome of one does not affect the other. Same for rolling a die and rolling it again.
- So "two events can be mutually exclusive and independent simultaneously" is false.

**Classical (a priori) definition**
- $P(E)=\dfrac{m}{n}=\dfrac{n(E)}{n(S)}$, $m$ = number of cases favourable to $E$ in $S$, $n$ = total number of cases in $S$.
- Since $E\subseteq S$: $E\cup S=S$, $E\cap S=E$, $E-S=\phi$, $S-E=\bar E$; hence $P(E)=\dfrac{n(E\cap S)}{n(S)}$.

**Equally likely events**
- $A$ and $B$ (in the same or in different sample spaces) are equally likely if $P(A)=P(B)$.
- Same space: die, $A$ = number $>4=\{5,6\}$, $B$ = perfect square $=\{1,4\}$: $P(A)=P(B)=\tfrac{2}{6}=\tfrac13$.
- Different spaces: die, $A$ = even, $P(A)=\tfrac36=\tfrac12$; coin, $B$ = head, $P(B)=\tfrac12$: equally likely although in different sample spaces.

**Day-of-week (calendar) problems**
- A 28-day February has exactly 4 of each weekday (deterministic), so $P(5 \text{ Sundays})=0$.
- Month of 31 days = 28 + 3 extra days. The 3 extra consecutive days are one of 7 equally likely triples (Sun,M,T), (M,T,W), ..., (S,Sun,M); 3 of them contain a Saturday, so $P(5 \text{ Saturdays in March}) = 3/7$.
- Leap year: $366 = 7\cdot 52 + 2$; the 2 extra days are one of 7 pairs, 2 contain Sunday, so $P(53 \text{ Sundays})=2/7$. (Non-leap: $365=7\cdot52+1$, $P=1/7$.)

**Frequency (empirical) definition**
- $P(E)=\lim_{n\to\infty}\dfrac{m}{n}$: repeat the trial a very large number of times $n$ and count $m$ occurrences. Teacher's practical example: whether it rains on a given date, recorded year by year over about 200 years (1878, 1879, ..., 2077) [partly illegible: exact date].

**Drawing from a sample**
- Successive draws (one at a time, with or without replacement): never use combination.
- Random draw (more than one item at a time): always use combination.

**Counting with combinations / gap method**
- Team selection: $n(E)=\binom{8}{5}\binom{5}{3}$, $n(S)=\binom{13}{8}$.
- No two girls together: seat the boys first ($5!$), then choose girls' places among the $6$ gaps $\times B_1\times B_2\times B_3\times B_4\times B_5\times$: $P(6,3)$ ways. $n(E)=5!\,P(6,3)$, $n(S)=8!$.

### Questions

Q1 [t=13:39] [CLASS] (deck Q13, continued from class 49) Which of the following statements is false?
a) Exhaustive events and exhaustive cases do not reveal the same aspect.
b) Two events $A_1$ and $A_2$ can be mutually exclusive and independent simultaneously.
c) A set of events $A_1,\dots,A_n$ are exhaustive if $A_1\cup\dots\cup A_n=S$, the sample space.
d) Two successive draws from the sample without replacement of the first become dependent events.
Answer: b (teacher marks a T, b F, c T, d T)
Worked: mutually exclusive is a single-trial idea, independence a multiple-trial idea (see notes).

Q2 [t=19:12] [CLASS] (deck Q14) Probability of an event $E$ in the sample space $S$ is:
a) $\frac{n(E\cup S)}{n(S)}$ b) $\frac{n(E\cap S)}{n(S)}$ c) $\frac{n(E-S)}{n(S)}$ d) $\frac{n(S-E)}{n(S)}$
Answer: b (ticked)
Worked: $E\subset S \Rightarrow E\cap S=E$, so $P(E)=n(E)/n(S)=m/n$.

Q3 [t=23:48] [CLASS] (deck Q15) Two events $A$ and $B$ are said to be equally likely if:
a) $P(A\cup B)=1$ b) $P(A)=P(B)$ c) $P(A\cap B)=1$ d) $P(A\cap B)=0$
Answer: b (teacher's note: "in the same sample space or different sample space if $P(A)=P(B)$, $A$ and $B$ are called equally likely")

Q4 [t=26:18] [CLASS] (deck Q16) A die is rolled thrice. What is the probability of getting a triplet?
a) 1/6 b) 1/36 c) 1/216 d) 5/216
Answer: b (ticked)
Worked: $n(S)=6^3=216$, triplets $(1,1,1),\dots,(6,6,6)$: $n(T)=6$; $P=6/216=1/36$. (checked)

Q5 [t=29:06] [CLASS] (deck Q17) What is the probability of getting 5 Sundays in the month of February in a non-leap year?
a) 1/7 b) 2/7 c) 0 d) 5/7
Answer: c (ticked)
Worked: 28 days = exactly 4 weeks, 4 Sundays always. (checked)

Q6 [t=34:57] [CLASS] (deck Q18) What is the probability of getting 5 Saturdays in the month of March?
a) 1/7 b) 2/7 c) 1 d) 3/7
Answer: d
Worked: 31 = 28 (deterministic, 4 Saturdays) + 3 random days; 7 possible triples, 3 contain Saturday: $3/7$. (checked by enumeration)

Q7 [t=37:51] [CLASS] (deck Q19) What is the probability of getting 53 Sundays in a leap year?
a) 53/366 b) 1/7 c) 2/7 d) 3/7
Answer: c (ticked)
Worked: $366 = 7\cdot52+2$, 2 extra days, 2 of the 7 pairs contain Sunday: $2/7$. Afterwards the teacher writes "non" above "leap" as a variant: non-leap year, $365=7\cdot52+1$, Answer (mine): $1/7$ (option b). (checked)

Q8 [t=43:24] [CLASS] (deck Q20) The frequency approach (mathematical approach) of definition of probability of an event A whose favorable cases in the sample space S is m and exhaustive cases in S is n is given by:
a) $\frac{m}{n}$ b) $\lim_{n\to0}\frac{m}{n}$ c) $\lim_{n\to\infty}\frac{m}{n}$ d) $\lim_{m,n\to\infty}\frac{m}{n}$
Answer: c (ticked)
Worked: a is the classical definition; frequency definition needs a very large number of trials.

Q9 [t=49:21] [CLASS] (deck Q21) A draw from a sample is said to be random if:
a) a sample (item) is drawn at a time with replacement
b) a sample (item) is drawn at a time without replacement
c) two samples (items) are drawn at a time with or without replacement
d) more one sample is (items are) drawn at a time with or without replacement
Answer: d (teacher underlines "more one" in d and writes "Random: more than one at a time"; no tick visible)
Worked: words in brackets are the teacher's handwritten corrections of the option text.

Q10 [t=53:12] [CLASS] (deck Q22) A class contains 8 boys and 5 girls. A team of 8 is to be formed. What is the probability that exactly 5 boys and 3 girls are in the team?
a) 560/1287 b) 66/1287 c) 40/1287 d) 11120/1287
Answer: a (ticked)
Worked: $\dfrac{\binom85\binom53}{\binom{13}{8}}=\dfrac{56\cdot10}{1287}=\dfrac{560}{1287}$. (checked)

Q11 [t=56:51] [CLASS] (deck Q23) 5 boys and 3 girls are to be seated in a row. What is the probability that no girls will be together?
a) 13/42 b) 11/42 c) 5/42 d) 1/14
Answer: $5/14$; the teacher corrects option c from 5/42 to 5/14 (corrected: option c printed as 5/42).
Worked: $n(E)=5!\,P(6,3)=120\cdot120$, $n(S)=8!$; $P=\dfrac{14400}{40320}=\dfrac{5}{14}$. (checked by sympy and by brute force over all $8!$ seatings)

### Syllabus topic
- Mathematics B, item 5: Elementary Statistics and Probability (classical and frequency definitions, equally likely / mutually exclusive / independent events). Q10-Q11 also use Algebra: permutation and combination.

### Off-syllabus
- None.

