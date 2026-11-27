# Avalon Space, IOE MSc Entrance Preparation: group g08a (Maths classes 47-48, statistics and probability)

- Group: g08a
- Classes: 47, 48
- Topics: elementary statistics: measures of central tendency (A.M., weighted and combined mean, G.M., H.M., median, mode, empirical relation) with MCQs (class 47); more central-tendency MCQs, partition values (quartiles, deciles, percentiles) and measures of dispersion (range, quartile deviation) with MCQs (class 48).
- Channel: Avalon Space (https://www.youtube.com/channel/UCaVvPpO3EuNXD10QzxE_G1g)
- Videos:
  - Class 47: https://www.youtube.com/watch?v=xJmcB-oGceM (1:00:43)
  - Class 48: https://www.youtube.com/watch?v=8geUTK5-7aE (1:09:30)
- Source of content: the screen only (typed slides in OpenBoard shared over Zoom, with red pen annotations; read from keyframes taken before each slide change). Times are MM:SS in the video (time of the keyframe that shows the finished working).

## Class 47: Measures of central tendency (https://www.youtube.com/watch?v=xJmcB-oGceM)

Slide title: "Measures of Central Tendency": Arithmetic Mean, Geometric Mean, Harmonic Mean, Median, Mode.

### Notes

**Arithmetic mean**
- (i) Unclassified (individual) data: $\bar x = \dfrac{x_1+x_2+\dots+x_n}{n} = \dfrac1n\sum_{i=1}^n x_i$.
- (ii) Grouped data ($x_i$ with frequencies $f_i$): $\bar x = \dfrac{f_1x_1+f_2x_2+\dots+f_nx_n}{f_1+f_2+\dots+f_n} = \dfrac{\sum f_ix_i}{\sum f_i}$.
- (iii) Short-cut (assumed mean) method: $\bar x = A + \dfrac{\sum f_id_i}{\sum f_i}$, where $d_i = x_i - A$, $A$ the assumed mean (pen note: $f_1(x_1-A)+f_2(x_2-A)+\dots = f_1d_1+f_2d_2+\dots$).
- (iv) Weighted mean of data $\{x_1,\dots,x_n\}$ with non-negative weights $\{w_1,\dots,w_n\}$: $\bar x = \dfrac{\sum w_ix_i}{\sum w_i}$, or $\bar x = A + \dfrac{\sum w_id_i}{\sum w_i}$ with $d_i = x_i - A$.
- (v) Combined mean of two data sets: $\bar x_{12} = \dfrac{n_1\bar x_1 + n_2\bar x_2}{n_1+n_2}$.

**Properties of A.M.**
- The sum of deviations of individual values from the A.M. is zero: $\sum_{i=1}^n f_i(x_i-\bar x) = 0$ (pen: $\sum fd = 0$ when $d$ is measured from $\bar x$).
- The sum of squares of deviations is least when taken from the A.M.: $\sum f_i(x_i-\bar x)^2$ is the least (compared with deviations from any other value).
- If $\bar x$ is the mean of $x_1,\dots,x_n$: the mean of $ax_1,\dots,ax_n$ is $a\bar x$; the mean of $x_1+a,\dots,x_n+a$ is $\bar x + a$.

**Geometric mean**
- Individual series: $G = (x_1x_2\cdots x_n)^{1/n}$; taking logs to base 10, $G = \operatorname{antilog}\left[\dfrac1n\sum_{i=1}^n \log x_i\right]$ (pen example: for 2, 3, 4, A.M. $=\frac{2+3+4}{3}$, G.M. $=(2\cdot3\cdot4)^{1/3}$).
- Frequency distribution: slide shows $G = \operatorname{antilog}\left[\dfrac1n\sum f_i\log x_i\right]$ (corrected: the divisor is $N=\sum f_i$, i.e. $G = \operatorname{antilog}\left[\dfrac{\sum f_i\log x_i}{\sum f_i}\right]$).

**Harmonic mean**
- Slide shows $H = \dfrac{n}{\frac1n\sum \frac1{x_i}}$ (corrected: $H = \dfrac{n}{\sum_{i=1}^n \frac1{x_i}}$, i.e. $\frac1H = \frac1n\sum\frac1{x_i}$; the extra $\frac1n$ on the slide is a slip).
- Frequency distribution: slide shows $H = \dfrac{\sum f_i}{\frac1n\sum \frac{f_i}{x_i}}$ (corrected: $H = \dfrac{\sum f_i}{\sum f_i/x_i}$).

**Median**
- Arrange the $n$ observations in ascending or descending order. $n$ odd: $M = \left(\frac{n+1}{2}\right)$th observation. $n$ even: $M = \dfrac{\left(\frac n2\right)\text{th obs.} + \left(\frac n2+1\right)\text{th obs.}}{2}$.
- For a frequency distribution, $n = \sum f_i$.
- Pen note: mean is a computational measure; median is a positional measure.
- Median of a discrete series: compute the cumulative frequency table; median position $\frac{N+1}{2}$; median = the value whose cumulative frequency equals $\frac{N+1}{2}$ or is just greater than it.

**Mode and relations between averages**
- Mode is the observation with maximum frequency, in general.
- $(\text{A.M.})(\text{H.M.}) = (\text{G.M.})^2$ (exact for two positive numbers).
- $\text{A.M.} > \text{G.M.} > \text{H.M.}$ (for positive values not all equal; equality when all equal).
- Empirical relation (moderately asymmetrical distribution): $\text{Mode} = 3\,\text{Median} - 2\,\text{Mean}$.

### Questions

Q1 [t=30:24] [CLASS] If the algebraic sum of deviations of 20 observations from 30 is 20, then the mean of the observations is:
a) 30 b) 29 c) 31 d) 30.5
Answer: c) 31
Worked: $d_i = x_i - 30$, $\sum d_i = 20$; $\bar x = A + \frac{\sum d}{n} = 30 + \frac{20}{20} = 31$.

Q2 [t=35:40] [CLASS] The weighted mean of the first $n$ natural numbers whose weights are equal to the squares of the corresponding numbers is:
a) $\frac{n+1}{2}$ b) $\frac{3n(n+1)}{2(2n+1)}$ c) $\frac{(n+1)(2n+1)}{6}$ d) $\frac{n(n+1)}{2}$
Answer: b)
Worked: $\bar x = \dfrac{1^2\cdot1+2^2\cdot2+\dots+n^2\cdot n}{1^2+2^2+\dots+n^2} = \dfrac{[n(n+1)/2]^2}{n(n+1)(2n+1)/6} = \dfrac{3n(n+1)}{2(2n+1)}$.

Q3 [t=42:28] [CLASS] The mean of $x_1,\dots,x_n$ is $\bar x$. Then the mean of the numbers $x_i + 2i$, $1\le i\le n$, is:
a) $\bar x + 2n$ b) $\bar x + n + 1$ c) $\bar x + 2$ d) $\bar x + n$
Answer: b) $\bar x + n + 1$
Worked: mean $= \dfrac{(x_1+\dots+x_n) + 2(1+2+\dots+n)}{n} = \bar x + \dfrac{2}{n}\cdot\dfrac{n(n+1)}{2} = \bar x + (n+1)$.

Q4 [t=45:24] [CLASS] The A.M. of a set of 50 numbers is 38. If two numbers of the set, namely 55 and 45, are discarded, the new A.M. of the remaining set is:
a) 38.5 b) 37.5 c) 36.5 d) 36
Answer: b) 37.5
Worked: $\sum x = 50\times38 = 1900$; new sum $= 1900-(55+45) = 1800$; new $n = 48$; mean $= 1800/48 = 37.5$.

Q5 [t=49:12] [CLASS] The mean of 100 items is 49. It was found that three items which should have been 60, 70, 80 were wrongly read as 40, 20, 50 respectively. The correct mean is:
a) 48 b) 82.5 c) 50 d) 80
Answer: c) 50
Worked: $\sum x = 4900$; correct sum $= 4900 - (40+20+50) + (60+70+80) = 5000$; mean $= 5000/100 = 50$.

Q6 [t=57:16] [CLASS] If a variable takes the discrete values $\alpha+4,\ \alpha-\frac72,\ \alpha-\frac52,\ \alpha-3,\ \alpha-2,\ \alpha+\frac12,\ \alpha-\frac12,\ \alpha+5$ ($\alpha>0$), then the median is:
a) $\alpha-\frac54$ b) $\alpha-\frac12$ c) $\alpha-2$ d) $\alpha+\frac54$
Answer: a) $\alpha - \frac54$
Worked: decreasing order $\alpha+5, \alpha+4, \alpha+\frac12, \alpha-\frac12, \alpha-2, \alpha-\frac52, \alpha-3, \alpha-\frac72$; $n=8$, median $= \frac{4\text{th}+5\text{th}}{2} = \frac{(\alpha-\frac12)+(\alpha-2)}{2} = \alpha-\frac54$.

Q7 [t=58:20] [CLASS] The mode of the items 0, 1, 6, 7, 2, 3, 7, 6, 6, 2, 6, 0, 5, 6, 0 is:
a) 0 b) 5 c) 6 d) 2
Answer: c) 6
Worked: 6 occurs 5 times (most); 0 occurs 3 times.

Q8 [t=60:40] [CLASS] If in a moderately asymmetrical distribution the mode and mean of the data are $6\lambda$ and $9\lambda$ respectively, then the median is:
a) $8\lambda$ b) $7\lambda$ c) $6\lambda$ d) $5\lambda$
Answer: a) $8\lambda$
Worked: Mode $= 3M_d - 2\bar x$: $6\lambda = 3M_d - 18\lambda \Rightarrow M_d = 24\lambda/3 = 8\lambda$.

All answers checked with sympy (scratch `g08a_chk47.py`); all agree with the teacher's marked/derived answers.

### Syllabus topic
- Section A Mathematics, item 5: Elementary Statistics and Probability (measures of central tendency). Q2 and Q3 also use sums of $k$, $k^2$, $k^3$ (Algebra: sequence and series).

## Class 48: Central tendency MCQs, partition values, measures of dispersion (range, quartile deviation) (https://www.youtube.com/watch?v=8geUTK5-7aE)

Continues the class 47 slide deck (slide questions 9-27). Opening 0:00-5:00 is the channel intro and a Viber-group QR code (no content). Slide question numbers are given in brackets.

### Notes

**Recap used in the MCQs**
- Mean of a frequency distribution: $\bar X = \dfrac{\sum fx}{\sum f}$.
- Combined mean: $\bar X_{12} = \dfrac{n_1\bar X_1 + n_2\bar X_2}{n_1+n_2}$.
- Median of a discrete series (hint on slide): the $\left(\frac{N+1}{2}\right)$th item after forming the c.f. table.
- When the mode is ill-defined (pen: "ill defined", grouping arrows drawn on the frequency row), use the empirical relation $\text{Mode} = 3\,\text{Median} - 2\,\text{Mean}$.
- Pen notes: mean is a computational measure of central tendency; median, quartiles, deciles, percentiles are positional measures.

**Partition values** (individual series and discrete series / ungrouped data; arrange in increasing order first)
- Quartiles divide the distribution into 4 equal parts: $Q_1$ (lower quartile), $Q_2$ (mid quartile, = median), $Q_3$ (upper quartile).
  $Q_i = i\times\left(\dfrac{n+1}{4}\right)$th item, $i=1,2,3$.
- Deciles divide it into 10 equal parts: $D_1,\dots,D_9$; $D_5$ = median. $D_i = i\times\left(\dfrac{n+1}{10}\right)$th item, $i=1,\dots,9$.
- Percentiles divide it into 100 equal parts: $P_1,\dots,P_{99}$; $P_{50}$ = median. $P_i = i\times\left(\dfrac{n+1}{100}\right)$th item, $i=1,\dots,99$.
- So $\text{Median} = Q_2 = D_5 = P_{50}$.
- Fractional position (as worked in Q9/Q11): $k.f$th item $= k\text{th item} + 0.f\,\big((k+1)\text{th item} - k\text{th item}\big)$.
- Slides also state "Median $= Q_2 = \frac{Q_1+Q_3}{2}$", "$D_5 = \frac{D_1+D_9}{2}$", "$P_{50} = \frac{P_1+P_{99}}{2}$" (corrected: these hold only for a symmetrical distribution; in general $Q_2$ need not be the average of $Q_1$ and $Q_3$).

**Measures of dispersion**: range; quartile deviation (semi-interquartile range); mean deviation; standard deviation. (Pen sketch: an average such as $\frac{M+B}{2}$ of a millionaire's and a beggar's income hides the spread, hence dispersion.)
- Range $= X_{\max} - X_{\min}$; coefficient of range $= \dfrac{X_{\max}-X_{\min}}{X_{\max}+X_{\min}}$ (for a continuous distribution: upper limit of last class and lower limit of first class).
- Interquartile range $= Q_3 - Q_1$.
- Quartile deviation (absolute measure): $\text{Q.D.} = \frac12(Q_3-Q_1)$.
- Coefficient of Q.D. (relative measure): $\dfrac{Q_3-Q_1}{Q_3+Q_1}$.
- Mean deviation and standard deviation are listed but not yet covered in this class.

### Questions

Q1 [t=05:20] [CLASS] (slide 9) In a class of 50 students 10 have failed and their average of marks is 2.5. The total marks secured by the entire class is 281. The average marks of those who have passed is:
a) 5.62 b) 2.56 c) 6.4 d) 4.6
Answer: c) 6.4
Worked: let $\bar z$ = average of the 40 passed students: $40\bar z + 10\times2.5 = 281 \Rightarrow \bar z = \frac{281-25}{40} = \frac{256}{40} = 6.4$.

Q2 [t=09:56] [CLASS] (slide 10) The mean age of a combined group of men and women is 30 years. If the mean age of the group of men is 32 and that of the group of women is 27, what is the percentage of men in the group?
a) 60% b) 40% c) 50% d) 55%
Answer: a) 60%
Worked: $30 = \frac{32n_1+27n_2}{n_1+n_2} \Rightarrow 2n_1 = 3n_2 \Rightarrow n_1:n_2 = 3:2$; % men $= \frac35\times100 = 60\%$.

Q3 [t=12:24] [CLASS] (slide 11) What is the value of the missing item in the following distribution if the mean is 115.86?
X: 110, 112, 113, 117, --, 125, 128, 130; f: 25, 17, 13, 15, 14, 8, 6, 2
a) 120 b) 122 c) 124 d) 118
Answer (mine): a) 120 (teacher set up $115.86 = \frac{110\times25+112\times17+\dots+z\times14+\dots}{100}$ but the solution was not shown).
Worked: $\sum f = 100$; known $\sum fx = 9906$; $9906 + 14z = 11586 \Rightarrow z = 120$.

Q4 [t=18:24] [CLASS] (slide 12) What is the missing frequency of the following distribution if the mean marks of the students is 31.47?
Marks: 10, 20, 30, 40, 50, 60, 70; No. of students: 20, 15, 12, 10, 4, --, 6
a) 11 b) 9 c) 7 d) 5
Answer (mine): $\mu \approx 8.01$, i.e. 8; none of the options fits (teacher only set up $31.47 = \frac{10\times20+\dots+60\mu+70\times6}{67+\mu}$; no answer shown).
Worked: $1880 + 60\mu = 31.47(67+\mu) \Rightarrow 28.53\mu = 228.49 \Rightarrow \mu = 8.009$. Check: $\mu=9$ gives mean 31.84, $\mu=7$ gives 31.08. The question's data or options look wrong.

Q5 [t=18:12] [CLASS] (slide 13) The median of the following distribution is:
Daily wages (Rs'00): 5, 7, 8, 10, 11; No. of workers: 20, 15, 12, 15, 18
a) Rs. 700 b) Rs. 800 c) Rs. 850 d) Rs 1000
Answer: b) Rs. 800
Worked: c.f. 20, 35, 47, 62, 80; $N = 80$; median = $\frac{80+1}{2} = 40.5$th item, which lies in c.f. 47, so $x = 8$, i.e. Rs. 800.

Q6 [t=34:24] [CLASS] (slide 14) The mode of the following distribution (same data as Q5) is:
a) Rs. 717.5 b) Rs. 877.5 c) Rs. 850 d) Rs. 977.5
Answer: 777.5 (teacher wrote 777.6 next to a); option a) "717.5" appears to be a misprint for 777.5.
Worked: the teacher marked the mode "ill defined" (by grouping) and used $\text{Mode} = 3\,\text{Median} - 2\,\text{Mean}$. Median = 8 (Q5). $\sum fx = 100+105+96+150+198 = 649$ (teacher's table shows $7\times15 = 85$; corrected: 105), $\bar X = 649/80 = 8.1125$; Mode $= 3(8) - 2(8.1125) = 7.775$, i.e. Rs. 777.5. (With the slip 85 the result would be 8.275.)

Q7 [t=32:32] [CLASS] (slide 15) The A.M. of $n$ observations is $M$. If the sum of $n-4$ observations is $\alpha$, then the mean of the remaining 4 observations is:
a) $nM+\alpha$ b) $\frac{nM+\alpha}{2}$ c) $\frac{nM-\alpha}{2}$ d) $\frac{nM-\alpha}{4}$
Answer: d) $\frac{nM-\alpha}{4}$
Worked: total sum $= Mn$; sum of the 4 $= Mn - \alpha$; mean $= \frac{Mn-\alpha}{4}$.

Q8 [t=37:40] [CLASS] (slide 16) The average weight of students in a class of 35 students is 40 kg. If the weight of a teacher be included the average rises by 1/2 kg; the weight of the teacher in kg is:
a) 40.5 b) 50 c) 41 d) 58
Answer: d) 58
Worked: $40.5 = \frac{35\times40 + z}{36} \Rightarrow z = 1458 - 1400 = 58$.

Q9 [t=45:24] [CLASS] (slide 17) The upper quartile of the observations 20, 18, 15, 16, 19, 25, 12, 14, 22 is:
a) 20 b) 18 c) 19 d) 21
Answer: d) 21
Worked: increasing order 12, 14, 15, 16, 18, 19, 20, 22, 25 ($N=9$); $Q_3 = 3\left(\frac{9+1}{4}\right) = 7.5$th item $= 7\text{th} + 0.5(8\text{th}-7\text{th}) = 20 + 0.5(22-20) = 21$.

Q10 [t=48:12] [CLASS] (slide 18) The first quartile of the following distribution is:
X: 1, 2, 3, 4, 5, 6, 7; f: 2, 5, 7, 10, 4, 3, 2
a) 2 b) 2.5 c) 3 d) 3.5
Answer: c) 3
Worked: c.f. 2, 7, 14, 24, 28, 31, 33; $N = 33$; $Q_1 = \frac{33+1}{4} = 8.5$th item, which lies in c.f. 14, so $Q_1 = 3$.

Q11 [t=52:04] [CLASS] (slide 19) With usual symbols, $D_3$ of the observations 6, 8, 5, 10, 4, 15, 16, 3 is:
a) 4.7 b) 4.5 c) 4 d) 3.5
Answer: a) 4.7
Worked: increasing order 3, 4, 5, 6, 8, 10, 15, 16 ($N=8$); $D_3 = 3\times\frac{8+1}{10} = 2.7$th item $= 2\text{nd} + 0.7(3\text{rd}-2\text{nd}) = 4 + 0.7(5-4) = 4.7$.

Q12 [t=52:04] [CLASS] (slide 19, follow-up) "Replace $D_3$ by $P_{65}$. Ans: ???" (i.e. find $P_{65}$ of the same data).
Answer (mine): 9.7
Worked: $P_{65} = 65\times\frac{9}{100} = 5.85$th item $= 8 + 0.85(10-8) = 9.7$.

Q13 [t=53:04] [CLASS] (slide 20) The relation between the median $M$, the second quartile $Q_2$, the fifth decile $D_5$ and the 50th percentile $P_{50}$ is:
a) $M = 4Q_2 = 10D_5 = 100P_{50}$ b) $M = Q_2 = D_5 = P_{50}$ c) $M > Q_2 > D_5 > P_{50}$ d) $M < Q_2 < D_5 < P_{50}$
Answer: b)

Q14 [t=56:48] [CLASS] (slide 21) Which of the following is not a measure of central tendency?
a) Mean b) Median c) Mode d) Range
Answer: d) Range

Q15 [t=58:08] [CLASS] (slide 22) Which of the following is not a positional measure of statistical observations?
a) Mean b) Median c) Quartiles d) Percentiles
Answer: a) Mean (pen: mean is a computational measure of central tendency).

Q16 [t=60:04] [CLASS] (slide 23) The coefficient of range of the observations 2, 3, 5, 5, 5, 7, 14, 18, 6, 25 is:
a) 0.23 b) 0.25 c) 0.75 d) 0.85
Answer: d) 0.85
Worked: $\frac{25-2}{25+2} = \frac{23}{27} = 0.852$.

Q17 [t=61:28] [CLASS] (slide 24) The coefficient of range of the following distribution is:
X: 15-20, 20-25, 25-30, 30-35; f: 8, 21, 15, 4
a) 0.4 b) 0.5 c) 0.6 d) 0.7
Answer: a) 0.4
Worked: $\frac{35-15}{35+15} = \frac{20}{50} = 0.4$.

Q18 [t=65:56] [CLASS] (slide 25) The coefficient of Q.D. of the observations 12, 14, 15, 16, 18, 19, 20, 22, 25 is:
a) 0.18 b) 0.20 c) 0.22 d) 0.24
Answer: a) 0.18 (teacher marked a without showing the numbers)
Worked (mine): $n=9$; $Q_1 = 2.5$th item $= 14 + 0.5(1) = 14.5$; $Q_3 = 7.5$th item $= 21$; coefficient $= \frac{21-14.5}{21+14.5} = \frac{6.5}{35.5} = 0.183$. Slide note: "You may be asked to find Q.D. only": $\frac12(Q_3-Q_1)$ (absolute measure) $= 3.25$.

Q19 [t=67:52] [CLASS] (slide 26) The marks obtained by 20 students in an internal assessment:
Marks: 8, 9, 10, 12, 15, 17, 19; No. of students: 2, 5, 5, 6, 1, 1, 0
The Q.D. is: a) 2 b) 2.5 c) 1.5 d) 3. And the coefficient of Q.D. is: (no options shown)
Answer (mine): Q.D. = c) 1.5; coefficient of Q.D. $= \frac{3}{21} = \frac17 \approx 0.143$ (teacher only wrote the formulas $\text{Q.D.} = \frac12(Q_3-Q_1)$, coeff $= \frac{Q_3-Q_1}{Q_3+Q_1}$).
Worked: c.f. 2, 7, 12, 18, 19, 20; $N = 20$; $Q_1 = \frac{21}{4} = 5.25$th item = 9 (5th and 6th items are both 9); $Q_3 = 15.75$th item = 12 (15th and 16th both 12); Q.D. $= \frac{12-9}{2} = 1.5$.

Q20 [t=69:24] [CLASS] (slide 27) If $Q_1 = 2.5$, $D_5 = 4$, then $Q_3$ is:
a) 1.5 b) 5.5 c) 4.5 d) 6.5
Answer: b) 5.5
Worked: $D_5 = Q_2 = 4$; teacher uses $Q_2 = \frac{Q_1+Q_3}{2} \Rightarrow Q_3 = 8 - 2.5 = 5.5$ (valid only if the distribution is assumed symmetric; that is the intended answer).

All answers checked with sympy/numpy (scratch `g08a_chk48.py`). Disagreements / issues: Q4 has no correct option (exact $\mu = 8.01$); Q6 correct value is 777.5, not printed exactly (option a reads 717.5), and the teacher's $f x$ entry 85 should be 105.

### Syllabus topic
- Section A Mathematics, item 5: Elementary Statistics and Probability (measures of central tendency, partition values, measures of dispersion: range, quartile deviation).
- Off-syllabus: none.
