# YouTube EC question videos, group g12

- Group: g12 (3 videos, all non-class "question" videos)
- Syllabus reference: README "Entrance syllabus", Section B (EC) blocks 1-7; Section A maths items
  are mapped to Section A blocks where a video mixes them in.
- Videos:
  - Pradip Budha Chhetri, "IOE Msc Entrance questions" (memory-based, uploaded 2023-03-27):
    https://www.youtube.com/watch?v=65PLJWk4PA8
  - Complete Software Solution, "IOE (Pulchowk Campus) Masters entrance preparation important
    questions" (uploaded 2020-02-22): https://www.youtube.com/watch?v=n3_HwCkjQQ4
  - Avalon Space, "Electrical Engineering Question Set - 1": https://www.youtube.com/watch?v=oTzC88e9Gvo
- Method: frames every 2 s (s2_<id>/), read only distinct screens; answers checked with
  `.venv` sympy/numpy (scratch scripts g12_chk_65.py, g12_chk_oT.py).

## Video 1: Pradip Budha Chhetri, memory-based IOE MSc EC questions (https://www.youtube.com/watch?v=65PLJWk4PA8)

Phone video (portrait) of two handwritten sheets; the author points at each line. Sheet 1 heading:
"MSC Questions for 2079 / Electronics and computer Faculty, IOE". Items are numbered 1-15 on
sheet 1 and continue with "16." on sheet 2, then a "Maths" list (i)-(vi). The left and right margins
are often cut by the camera; reconstructed text below comes from several frames.

Label for every item: `OLD IOE MSc EC (memory-based, video uploaded 2023-03-27); screen: "MSC Questions for 2079"`
(abbreviated below as **OLD-MB 2079**).

**Notes** (facts stated on the sheets)
- Maximum power transfer: occurs when load resistance $R_L$ equals the internal (source) resistance.
- Series resonance: current at resonance $I_0 = V/R$ depends on $R$ only.
- Tuned amplifier uses an LC tank circuit; slew rate unit V/s (usually V/$\mu$s).
- Octal-to-binary (8:3) encoder needs 3 OR gates; an $8{:}1$ MUX needs $\log_2 8 = 3$ select lines.
- Wideband FM bandwidth depends on the modulation index; RAKE receivers use correlators.
- `ADD A` is a one-address (accumulator) instruction; code reuse in OOP = inheritance.
- IPv6 base header = 40 bytes; ARP gives the MAC address for an IP address.
- Palindromes cannot be recognised by an FSA; pumping lemma proves a language is not regular.

**Questions**

Q1 [t=00:16] [OLD-MB 2079] The area of feasible region for the constraints $x+3y\ge 3$, $x\ge 0$, $y\ge 0$ will be
(side note on sheet: $\frac{y}{1}+\frac{x}{3}\ge 1$)
i) bounded ii) unbounded iii) convex iv) concave
Answer (circled): ii) unbounded.
Worked: region lies above the line through $(3,0)$ and $(0,1)$; $(t,0)$ is feasible for every $t\ge 3$, so it is unbounded. (Note: it is also convex, as every LP feasible region is; the intended answer is "unbounded".)
Syllabus: Section A, 2 Algebra (linear programming).

Q2 [t=00:16] [OLD-MB 2079] Pumping lemma is used to prove that ___.
Answer: a language is not regular. Syllabus: B7 Discrete Structure (finite state automata).

Q3 [t=00:16] [OLD-MB 2079] A graph with no edges between them [the vertices] is called ___.
Answer (sheet): Empty (or trivial graph).
Worked: "null/empty/edgeless graph" is the standard name; strictly, "trivial graph" means a single vertex with no edges, so prefer "empty (null) graph". Syllabus: B7 (graph theory).

Q4 [t=01:28] [OLD-MB 2079] In maximum power transfer theorem, maximum power transfer occurs when it [load resistance] is ___ to internal resistance.
Answer: equal. Worked: $P_L = V^2R_L/(R_s+R_L)^2$ is maximum at $R_L=R_s$. Syllabus: B1 Electrical Circuit and System.

Q5 [t=01:28] [OLD-MB 2079] The value of current at resonance is dependent upon (R and C, R and L, R, LRC).
Answer: R only. Worked: at series resonance $X_L=X_C$, $Z=R$, $I_0=V/R$. Syllabus: B1 (resonance).

Q6 [t=01:28] [OLD-MB 2079] The tuned amplifier circuit uses ___.
Answer: LC tank circuit. Syllabus: B2 Electronics Circuit and System (tuned amplifiers).

Q7 [t=01:28] [OLD-MB 2079] The unit of slew rate is ___.
Answer: V/sec (in practice V/$\mu$s). Syllabus: B2 (op-amp characterization).

Q8 [t=01:28] [OLD-MB 2079] The number of OR gates required in octal to binary encoder (8:3 encoder) is ___.
Answer: 3. Worked: one OR gate per output bit, $Y_2=D_4+D_5+D_6+D_7$, etc. Syllabus: B3 Computer Architecture (combinational logic).

Q9 [t=01:28] [OLD-MB 2079] The number of select lines in 8:1 MUX is ___.
Answer: 3. Worked: $8=2^3$. Syllabus: B3.

Q10 [t=01:28] [OLD-MB 2079] The wideband FM is dependent upon ___.
Answer (circled): i) modulation index [other options not legible]. Syllabus: B5 Communication System.

Q11 [t=01:28] [OLD-MB 2079] The rake receivers use i) correlators ii) detectors.
Answer (underlined): i) correlators. Syllabus: B5 (digital communication, spread spectrum).

Q12 [t=03:28] [OLD-MB 2079] `ADD A` is a ___ instruction.
Answer: one address. Syllabus: B3 (instruction set).

Q13 [t=03:28] [OLD-MB 2079] Reuse concept is of ___.
Answer: inheritance. Syllabus: B6 Object Oriented Programming.

Q14 [t=03:28] [OLD-MB 2079] Size of IPv6 header is ___.
Answer: 40 bytes. Syllabus: B4 Computer Networks.

Q15 [t=04:00] [OLD-MB 2079] ARP address provides ___ [co(rresponding to the)] IP address. [partly illegible]
Answer: MAC address. Syllabus: B4.

Q16 [t=05:30] [OLD-MB 2079] Palindromes can / cannot be recognized by FSA.
Answer (underlined): cannot. Worked: $\{ww^R\}$-type languages need unbounded memory (pumping lemma). Syllabus: B7.

Q17 [t=05:52] [OLD-MB 2079] The instruction fetch ends with ___.
Answer (sheet): decoding the data in MBR and placing it in IR. [left margin partly illegible]
Worked: fetch cycle: PC -> MAR, memory -> MBR (MDR), MBR -> IR. Syllabus: B3.

Maths part of the same sheet (Section A; kept because the syllabus includes Section A):

Q18 [t=05:30] [OLD-MB 2079] (i) $\displaystyle\int_0^{\pi/2}\frac{dx}{1+\sqrt{\cot x}}$
Answer (mine): $\pi/4$. Worked: with $I'$ using $x\to \pi/2-x$, $I+I'=\int_0^{\pi/2}dx$, $I=I'$, so $I=\pi/4$ (numeric check 0.785398). Syllabus: A4 Calculus.

Q19 [t=05:52] [OLD-MB 2079] (ii) $\dfrac{\text{some expression}}{z^3}$ is a pole of order ___. [stem only partly remembered]
Answer (sheet): 3 ($z=0$ is a pole of order 3, provided the numerator is non-zero at 0). Syllabus: A2 (complex numbers; poles are only marginally in the syllabus).

Q20 [t=05:52] [OLD-MB 2079] (iii) If $(a^2+b^2)x^2-2(ac+bd)x+(c^2+d^2)=0$ has equal roots, then ___.
Answer (sheet): $ad=bc \Rightarrow \dfrac{a}{b}=\dfrac{c}{d}$.
Worked: $D=4(ac+bd)^2-4(a^2+b^2)(c^2+d^2)=-4(ad-bc)^2=0$. Syllabus: A2 Algebra.

Q21 [t=07:00] [OLD-MB 2079] (iv) A has double the money of B. If A gives Rs 50 to B, the ratio is interchanged. What is the total sum of money?
Answer (sheet): Ans 150. Worked: $A=2B$, $A-50 : B+50 = 1:2$ gives $A=100$, $B=50$. Syllabus: A2 (equations).

Q22 [t=07:00] [OLD-MB 2079] (v) If $a,b,c$ are in AP and $a,x,b$ and $b,y,c$ are in GP, then $x^2, b^2, y^2$ are in a) AP b) GP c) HP.
Answer: a) AP. Worked (sheet): $2b=a+c$, $x^2=ab$, $y^2=bc$; adding, $x^2+y^2=b(a+c)=2b^2$. Syllabus: A2 (sequence and series).

Q23 [t=08:16] [OLD-MB 2079] (vi) If $\vec F = yz\,\hat i + zx\,\hat j + xy\,\hat k$, then the scalar potential is ___. [z/2 in the stem hard to tell apart; the working uses $\nabla(xyz)$]
Answer (sheet): $\phi = xyz + c$. Worked: $\nabla(xyz)=(yz,\,xz,\,xy)=\vec F$. Syllabus: A3 Vector Analysis.

**Syllabus topic**: B1 (Q4-5), B2 (Q6-7), B3 (Q8-9, Q12, Q17), B4 (Q14-15), B5 (Q10-11), B6 (Q13),
B7 (Q2-3, Q16); Section A: A2 (Q1, Q19-22), A3 (Q23), A4 (Q18).

## Video 2: Complete Software Solution, "important questions" (https://www.youtube.com/watch?v=n3_HwCkjQQ4)

Label would be `COACHING-IMPORTANT 2076`, but nothing was recorded: every slide (10:14 of
PowerPoint) is for the **M.Sc. Architecture** entrance, not EC. Contents slide: design philosophy
of architects, designers of renowned buildings, authors of architecture books, planners of cities,
ancient monuments, world heritage sites, planning theories, land development projects, LEED,
miscellaneous (e.g. "First planned city of Nepal: Birjung", "Star rating of an air conditioner
helps in estimating: cooling capacity"). Ends with a book advert "Building and Architecture
Subgroup".

**Off-syllabus**: whole video (architecture stream); 0 questions kept.

## Video 3: Avalon Space, Electrical Engineering Question Set - 1 (https://www.youtube.com/watch?v=oTzC88e9Gvo)

Scrolling PDF: "Tribhuvan University, Institute of Engineering, M.E./M.Sc. Entrance Model
Examination 2080-01-05, Subject: Stream Specialized (Electrical Engineering), Time 1 hour, Full
Marks 50", 50 MCQs, answer key at the end ("Answer 2080-01-05 (Electrical)"). It is a coaching
**model** exam, so every kept item is `CLASS` (screen label: "Model Examination 2080-01-05").
Kept: items inside the EC syllabus (B1 circuits; B2 transistor configurations and introduction to
power electronics).

**Notes** (from the kept items)
- Thevenin resistance: short voltage sources, open current sources.
- At maximum power transfer, efficiency $=50\%$.
- Three phase star: $V_L=\sqrt3 V_{ph}$, $I_L=I_{ph}$. Two-wattmeter method: $P=W_1+W_2$, $Q=\sqrt3(W_1-W_2)$.
- Two-port: reciprocal if $AD-BC=1$; T-network $Z_{11}=Z_1+Z_3$.
- Full-wave rectifier efficiency $8/\pi^2=81.2\%$; full converter $V_{dc}=\frac{2V_m}{\pi}\cos\alpha$;
  three-phase half-wave $V_{dc}=\frac{3\sqrt3 V_m}{2\pi}$; chopper $V_{rms}=\sqrt D\,V_s$.

**Questions** (Qk = paper number; key from the screen)

Q1 [t=00:22] [CLASS] Thevenin resistance is found by a) shorting all voltage sources b) opening all current sources c) shorting all voltage sources and opening all current sources d) opening all voltage sources and shorting all current sources.
Answer (key): c. Syllabus: B1.

Q2 [t=00:22] [CLASS] The efficiency of power transfer when load receives maximum power is a) 25% b) 50% c) 75% d) 100%.
Answer (key): b. Worked: $R_L=R_s$ so half the source power is lost in $R_s$. Syllabus: B1.

Q3 [t=00:22] [CLASS] In a purely inductive circuit a) voltage and current in phase b) voltage leads current by 90 degree c) current leads voltage by 90 degree d) none.
Answer (key): b. Syllabus: B1.

Q4 [t=00:22] [CLASS] A series LCR circuit of $L=2$ mH, $C=5$ mF and $R=10\,\Omega$ is supplied by $e(t)=100\sin(314t)$ V. The approximate power consumption is a) 100 W b) 200 W c) 400 W d) 500 W.
Answer (key): d. Worked: $X_L=0.628\,\Omega$, $X_C=0.637\,\Omega$, $|Z|\approx 10.00\,\Omega$; $I_{rms}=70.7/10=7.07$ A; $P=I^2R=500$ W (checked). Syllabus: B1.

Q5 [t=00:40] [CLASS] For a star connected three phase AC circuit: a) $V_L=V_{ph}$, $I_{ph}=3I_L$ b) $V_L=\sqrt3V_{ph}$, $I_{ph}=I_L$ c) $V_{ph}=V_L$, $I_L=I_{ph}$ d) none.
Answer (key): b. Syllabus: B1 (three phase).

Q6 [t=01:18] [CLASS] Two-wattmeter readings $W_1$, $W_2$. The reactive power is a) $W_1+W_2$ b) $W_1-W_2$ c) $\sqrt3(W_1+W_2)$ d) $\sqrt3(W_1-W_2)$.
Answer (key): d. Syllabus: B1 (three phase power).

Q7 [t=01:18] [CLASS] Kirchhoff's laws are applicable to a) linear only b) non-linear only c) time varying only d) all of these.
Answer (key): d. Syllabus: B1.

Q8 [t=01:18] [CLASS] A capacitor is connected in series with a dc source at $t=0$. At $t=\infty$ the capacitor acts as a) open circuit b) closed circuit c) both d) none.
Answer (key): a. Syllabus: B1 (transients).

Q9 [t=01:58] [CLASS] The $Z_{11}$ parameter of the given two-port network is (figure: T-network, series $5\,\Omega$ from port 1, series $5\,\Omega$ to port 2, shunt $5\,\Omega$ to the common line) a) $5\,\Omega$ b) $10\,\Omega$ (b) $15\,\Omega$ d) $20\,\Omega$ (option c misprinted as "(b)").
Answer (key): b, $10\,\Omega$. Worked: port 2 open, $Z_{11}=5+5=10\,\Omega$. Syllabus: B1 (two-port).

Q10 [t=02:00] [CLASS] If A, B, C, D are the transmission parameters of a two-port network, the network is reciprocal if a) $AB-CD=0$ b) $AB-CD=1$ c) $AD-BC=0$ d) $AD-BC=1$.
Answer (key): d. Syllabus: B1 (two-port).

Q40 [t=06:00] [CLASS] The equivalent resistance of the given circuit is (figure: three $R$ in series between terminals P and Q; a top wire joins P to the node between the 2nd and 3rd $R$; a bottom wire joins the node between the 1st and 2nd $R$ to Q) a) $R$ b) $3R$ c) $R/3$ d) zero.
Answer (key): c. Worked: the wires make the nodes {P, node 2-3} and {node 1-2, Q} the same, so all three resistors sit between P and Q in parallel: $R/3$. Syllabus: B1.

Q41 [t=06:00] [CLASS] Which configuration has high input impedance? a) common-emitter b) common-base c) common-collector d) all equal.
Answer (key): c. Syllabus: B2 (amplifiers).

Q42 [t=06:00] [CLASS] Which power electronic device is used for high frequency switching? a) GTO b) IGBT c) BJT d) MOSFET.
Answer (key): d. Syllabus: B2 (introduction to power electronics).

Q43 [t=06:00] [CLASS] Which element is needed for $di/dt$ protection in a thyristor during switching on? a) series inductor b) shunt inductor c) series R-C d) parallel R-C.
Answer (key): a. Syllabus: B2 (power electronics).

Q44 [t=07:00] [CLASS] If $I_H$ and $I_L$ are holding and latching currents of a thyristor, a) $I_H<I_L$ b) $I_H>I_L$ c) $I_H=I_L$ d) none.
Answer (key): a. Syllabus: B2.

Q45 [t=07:00] [CLASS] The efficiency of full wave rectifier is a) 80% b) 81% c) 82% d) 83%.
Answer (key): b. Worked: $8/\pi^2=81.06\%$ (often quoted as 81.2%). Syllabus: B2 (power supplies).

Q46 [t=07:00] [CLASS] $v(t)=100\sin(314t)$ V is applied to a full wave controlled rectifier with firing angle $30^\circ$. The average output voltage is a) 63.6 V b) 59.4 V c) 55.1 V d) 29.7 V.
Answer (key): c. Worked: key assumes continuous conduction (highly inductive load): $\frac{2V_m}{\pi}\cos\alpha=55.13$ V. With a resistive load (or a semi-converter), $\frac{V_m}{\pi}(1+\cos\alpha)=59.40$ V, option b. The stem names no load, so it is ambiguous; c is right only for a continuous-current load. Syllabus: B2 (power electronics).

Q47 [t=07:00] [CLASS] A 220 V phase voltage is applied to a three phase single way (half-wave) uncontrolled rectifier. The average output is a) 128.6 V b) 257.3 V c) 261.5 V d) 514.6 V.
Answer (key): b. Worked: $V_m=\sqrt2\cdot 220=311.1$ V, $V_{dc}=\frac{3\sqrt3}{2\pi}V_m=257.3$ V (checked). Syllabus: B2.

Q48 [t=07:58] [CLASS] Which harmonics are absent in the output ac of an inverter? a) even b) odd c) multiple of 3 d) none.
Answer (key): a. Worked: half-wave (quarter-wave) symmetric square-wave output has only odd harmonics. Syllabus: B2.

Q49 [t=07:58] [CLASS] 10 V is applied to a step-down chopper with duty cycle 0.25. The rms output is a) 2.5 V b) 5 V c) 7.5 V d) 10 V.
Answer (key): b. Worked: $V_{rms}=\sqrt{0.25}\cdot 10=5$ V (average would be 2.5 V). Syllabus: B2 (switched power supplies).

Q50 [t=07:58] [CLASS] Which class of chopper performs regenerative braking? a) A b) B c) C d) D.
Answer (key): b. Worked: class B works in quadrant II (negative current), returning energy to the source. Syllabus: B2.

**Off-syllabus** (skipped, 29 items): Q11-Q22 (magnetics, transformers, synchronous, induction and dc
machines, transmission line ABCD, per-unit), Q23-Q36 (insulators, sag, distribution, load flow,
Gauss-Seidel, load curve, stability, symmetrical components, protection), Q37-Q39 (circuit
breakers, relays, zero sequence).

**Syllabus topic**: B1 Electrical Circuit and System (Q1-Q10, Q40); B2 Electronics Circuit and
System, incl. introduction to power electronics (Q41-Q50).

## Summary

- Videos: 3 (2 with kept content; n3_HwCkjQQ4 is architecture, nothing kept).
- OLD (memory-based, screen "MSC Questions for 2079"): 23 items (17 EC Section B + 6 maths).
- CLASS (Avalon model exam 2080-01-05): 21 items kept (11 B1, 10 B2).
- Key disagreement: Avalon Q46 (key c = 55.1 V assumes continuous conduction; resistive load gives 59.4 V, b).
- Sheet wording note: video 1 Q3 "trivial graph" is not the standard name for an edgeless graph.
