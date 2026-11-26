# EC Section B: Electrical Circuits, Electronics Circuits & Systems, and Communication Systems. Research notes

Research notes only. These are not book text. Every question below was copied from a public source and is labelled with its source, year and type. No question here was written by us. Where a source gives no answer key, the "Expected" line is **our** answer (researcher-solved), and the label says so.

Transcription conventions:
- Text extracted from PDFs lost superscripts, subscripts and Greek letters. We restored these in LaTeX math and flagged each one with **[restored]**.
- Typos that are in the source itself ("transfer from source", "Two's component", "Wein") are left unchanged.
- Options are labelled as in the source: a)/b) for NEC, A./B. for recall sets, (A)/(B) or 1./2. for GATE.
- Questions that depend on a figure we could not see were dropped (see Sources: dead ends).

---

## Syllabus

Source: the official IOE M.Sc. entrance curriculum for the EC stream, Section B (50 MCQs x 1 mark, 10% negative marking), republished by edusanjal [ec1_edusanjal_ecsyll].

- **1. Electrical Circuit and System [5]**: Ohm's law, KCL/KVL; Thevenin, Norton and maximum power transfer; active, reactive and apparent power in 1-phase and 3-phase; resonance; transient and steady-state response; pole-zero; two-port networks.
- **2. Electronics Circuit and System [10]**: IC technology and device models; op-amp circuits and characterization; power supplies and regulators; untuned and tuned amplifiers; oscillators; DAC/ADC; instrumentation and isolation amplifiers; log/antilog amplifiers; communication circuits; SMPS; power electronics.
- **5. Communication System [4]**: analog and digital communication.
- Together these are 19 of the 50 Section-B marks. The rest of Section B: Computer Architecture [10], Computer Networks [5], OOP/C++ [8], Discrete Structure [8] (covered in `ec-arch-networks.md` and `ec-oop-discrete.md`).

---

## Found questions

No IOE M.Sc. EC past paper or official IOE model set with Section-B circuits, electronics or communication questions was found online (see Sources: dead ends). The closest public material, in priority order:
1. **Official NEC registration (licence) exam model questions** that cover the same B.E.-level content: the Nov 2025 100-question **Electronics and Communication Engineering (AExE)** set on nec.gov.np [ec1_nec_aexe2025]; the older 60+20 **Electrical and Electronics (AEEE)** set [ec1_utc_aeee]; and the older 60+20 **Electronics, Communication & Information (ECIE)** set on Scribd [ec1_scribd_ecie].
2. **Memory-based NEC licence past questions** (BCT Mangsir 2080; Poush 2082; Yashi Academy ECIE compilation).
3. **NTC/PSC** (Nepal Telecom Level-7 model written question).
4. **GATE EC** past questions from ec.gateoverflow.in, GeeksforGeeks PYQ quizzes and ExamSide.

Numbering is continuous across the file.

### A. Electrical Circuits and Systems

#### A1. NEC Registration Exam: official Model Question, Electronics and Communication Engineering (AExE), 100 x 1
Source for all items in A1: [ec1_nec_aexe2025], https://nec.gov.np/uploads/Model%20Question%20Registration/1763714764825_Model%20question%20of%20Electronics%20and%20Communication%20Engineering.pdf. Type: **NEC-licence (official model)**. Posted Nov 2025. **No answer key is published.** The "Expected" lines are ours (researcher-solved).

1. **Q2.** Maximum power that can be transfer from source to load is:
   a) 25%  b) 75%  c) 50%  d) 100%
   Expected (ours): c (efficiency at maximum power transfer is 50%).
2. **Q3.** Power factor $R/Z$ **[restored]** has maximum value of:
   a) 0.0  b) 0.5  c) 1.0  d) 1.5
   Expected (ours): c.
3. **Q62.** When a sinusoidal voltage is applied across RL parallel circuit so that R=X L the phase angle will be l
   (a) 45º lagging  (b) 45º leading  (c) 90º lagging  (d) 90º lagging
   Expected (ours): a (total current lags the voltage by 45°). Note the source repeats "90º lagging" in (c) and (d).
4. **Q63.** What would be the nature of 'ZL' if 'Zeq' reactance is inductive according to maximum power transfer theorem?
   a) Inductive  b) Capacitive  c) Resistive  d) Reactive
   Expected (ours): b ($Z_L = Z_{eq}^*$).

#### A2. NEC Registration Exam: Model Question, Electrical and Electronics Engineering (AEEE), older 60x1 + 20x2 format
Source: [ec1_utc_aeee], https://unitedtechnicalcollege.edu.np/wp-content/uploads/2025/06/NEC-ELEELX.pdf (a college re-host of the NEC model set, uploaded June 2025; the nec.gov.np original was not fetched). Type: **NEC-licence (model, re-hosted)**. No answer key. The "Expected" lines are ours.

5. **Q4.** At series resonance, the voltage across L or C is
   a) Equal to applied voltage  b) Less than applied voltage  c) Much more than applied voltage  d) Equal to voltage across R
   Expected (ours): c (magnified by Q).
6. **Q5.** The minimum phase transfer function is the one having …….
   a) Poles and zeros in right hand side  b) Poles and zeros in left hand side  c) Poles in left hand side and zeros in right hand side  d) Poles in right hand side and zeros in left hand side
   Expected (ours): b.
7. **Q6.** If the polynomial P(s) and its derivative gives a continued fraction expansion with …………………… coefficients, then the polynomial P(s) is Hurwitz.
   a) All negative  b) All positive  c) Positive or negative  d) Positive and negative
   Expected (ours): b.
8. **Q61.** If P is the power of a star connected system, then the power of an equivalent delta connected system will be ……….
   a) P  b) 2P  c) 3P  d) P/3
   Expected (ours): c, the usual key (same per-phase impedances reconnected in delta on the same line voltage). Ambiguous: a truly "equivalent" delta (Z_Δ = 3Z_Y) draws the same power P.
9. **Q62.** A 400 mH coil of negligible resistance is connected to an AC circuit in which an effective current of 6 mA is flowing. Find out the voltage across the coil if the frequency is 1000 Hz.
   a) 15.07V  b) 15079.67 V  c) 150.79 V  d) 15079 V
   Expected (ours): a ($X_L = 2\pi \cdot 1000 \cdot 0.4 = 2513\ \Omega$; $V = 6\text{ mA} \times 2513 = 15.08$ V).

#### A3. NEC Registration Exam: Model Question, Electronics, Communication & Information Engineering (ECIE), older 60+20 format
Source: [ec1_scribd_ecie], https://www.scribd.com/document/871587873/E-C-IE. This is a Scribd upload (2025) of the pre-2025 NEC model set. Its text is font-obfuscated; it was decoded with a substitution table by the earlier researcher (`ec-arch-networks.md`). Type: **NEC-licence (model, unofficial upload)**. No answer key. The "Expected" lines are ours.

10. **Q1.** KVL is performed using:
    a. Nodal analysis  b. Mesh analysis  c. Voltage analysis  d. Voltage ratio
    Expected (ours): b.
11. **Q2.** A source delivers maximum power to a resistance through a network. The ratio of power delivered to the source power:
    a. Is always 0.5.  b. May be 0.5 or less.  c. May be 0.5 or more.  d. Always 1.0
    Expected (ours): b. The Thevenin equivalent gives 50%, but extra internal dissipation (for example a shunt resistor across the source) lowers the real efficiency. Low confidence: some keys give c.
12. **Q3.** The peak factor is the ratio of:
    a. Peak and rms values.  b. Peak and average values.  c. Rms and average values.  d. Average values of two consecutive waves.
    Expected (ours): a (crest factor; for a sine it is $\sqrt{2}$).

#### A4. NEC licence: memory-based past questions, BCT, Mangsir 2080 ("BCT Past Question Collection – TP")
Source: [ec1_scribd_bct2080], https://www.scribd.com/document/929952049/Computer-Engineering-Nec-Past-Questions. The same items appear in the Studocu copy (tapendrapandey.com watermark) [ec1_studocu_bct2080] and in the raw recall list [ec1_scribd_necrecall2080]. Type: **NEC-licence (memory-based, coaching compilation)**. Answers are the "A:" lines in the source.

13. Q: What is the relationship between terminal voltage and emf? a) Terminal voltage is equal to emf b) Terminal voltage is greater than emf c) Terminal voltage is less than emf d) There is no relationship between terminal voltage and emf. **A: Terminal voltage is less than emf.**
14. Q: If a delta connection has 3 ohms resistance, what is the equivalent resistance in star connection? a) 1 ohm b) 3 ohms c) 9 ohms d) 27 ohms. **A: 1 ohm.**
15. Q: How is frequency defined in AC? a) Number of waves per second b) Time period of one wave c) Amplitude of the wave d) Phase difference between voltage and current. **A: Number of waves per second.**
16. Q: Which of the following is based on the principle of conservation of charge? a) KCL b) KVL c) Ohm's Law d) Coulomb's Law. **A: a) KCL.**
17. Q: What is a key property of bilateral circuits? a) They only allow current to flow in one direction b) They have different impedances for different directions of current flow c) They have the same impedance regardless of the direction of current flow d) They require AC power sources to function. **A: c.**
18. Q: What type of value is a 230V rating on a heater? a) Peak value b) Average value c) RMS (Root Mean Square) value d) Instantaneous value. **A: c) RMS.**
19. Q: If three 2-ohm resistors are connected in a triangle, what is the resistance measured between any two terminals? a) 0.67 ohms b) 1 ohm c) 1.33 ohms d) 2 ohms. **A: 1.33 ohms.** (2 ∥ 4 = 4/3 Ω.)
20. Determine the resonant frequency for the specifications: R = 10Ω, L = 0.1H, C = 10µF. a) 157 b) 158 c) 159 d) 160. **Answer: c** (source: $f_r = 1/(2\pi\sqrt{LC}) = 159.2$ Hz).
21. Q: How does capacitive reactance change with increasing frequency? a) Capacitive reactance increases b) Capacitive reactance decreases c) Capacitive reactance remains constant d) Capacitive reactance becomes zero. **A: b.**
22. The raw recall list [ec1_scribd_necrecall2080] also records, without full options: "Suppose an AC circuit is in resonance , then it has....( High impedance, low resistance )". No key. Expected (ours): for a series RLC, minimum impedance (= R); for a parallel tank, maximum impedance. Low-quality recall.

#### A5. NEC licence: memory-based past questions, Poush 2082
Source: [ec1_scribd_nec2082], https://www.scribd.com/document/1063433808 (titled "Nec 2082 Model Question Paper"; header "NEC LICENSE EXAM PAST QUTIONS (2082/Poush)"; it says it was compiled from examinee recollections and is not official). Type: **NEC-licence (memory-based)**. Answers are the ✔ marks in the source.

23. **1.** What does the superposition theorem not calculate? A. Voltage B. Current C. Power D. Resistance. **✔ C (Power).**
24. **13.** Time constant of an RL circuit is: A. R/L B. L/R C. RC D. 1/RC. **✔ B.**
25. **35.** In an RLC circuit, the phase difference between voltage and current depends on: A. Resistance only B. Inductance only C. Capacitance only D. R, L, and C. **✔ D.**
26. **37.** Power factor is the ratio of: A. Apparent / Reactive B. Real power / Apparent power C. Reactive / Real D. Voltage / Current. **✔ B.**
27. **38.** In DC circuits, power factor is: A. 0 B. 0.5 C. 1 D. Depends on frequency. **✔ C.**

#### A6. GATE EC: circuits
Type: **GATE (EC)**. Text from ec.gateoverflow.in [ec1_goec]. Some pages show an answer key; otherwise the answer is ours.

28. **GATE ECE 2003 Q2.** A source of angular frequency $1$ rad/sec has a source impedance consisting of $1\ \Omega$ resistance in series with $1$ H inductance. The load that will obtain the maximum power transfer is
    1. $1\ \Omega$ resistance  2. $1\ \Omega$ resistance in parallel with $1$ H inductance  3. $1\ \Omega$ resistance in series with $1$ F capacitor  4. $1\ \Omega$ resistance in parallel with $1$ F capacitor
    URL: https://ec.gateoverflow.in/2783/gate-ece-2003-question-2. Expected (ours): 3 ($Z_L = 1 - j1$).
29. **GATE ECE 2014 Set 1 Q31.** A $230$ V rms source supplies power to two loads connected in parallel. The first load draws $10$ kW at $0.8$ leading power factor and the second one draws $10$ kVA at $0.8$ lagging power factor. The complex power delivered by the source is
    1. $(18 + j1.5)$ kVA  2. $(18 - j1.5)$ kVA  3. $(20 + j1.5)$ kVA  4. $(20 - j1.5)$ kVA
    URL: https://ec.gateoverflow.in/378/gate-ece-2014-set-1-question-31. Expected (ours): 2 (load 1: 10 − j7.5; load 2: 8 + j6).
30. **GATE ECE 2016 Set 1 Q9.** Consider a two-port network with the transmission matrix: $T = \begin{pmatrix}A & B \\ C & D\end{pmatrix}$. If the network is reciprocal, then
    1. $T^{-1} = T$  2. $T^2 = T$  3. Determinant $(T) = 0$  4. Determinant $(T) = 1$
    URL: https://ec.gateoverflow.in/855/gate-ece-2016-set-1-question-9. Expected (ours): 4.
31. **GATE ECE 2006 Q30.** A two-port network is represented by ABCD parameters given by $[V_1; I_1] = [A\ B; C\ D][V_2; -I_2]$. If port-2 is terminated by $R_L$, then input impedance seen at port-1 is given by
    1. $\frac{A+BR_L}{C+DR_L}$  2. $\frac{AR_L+C}{BR_L+D}$  3. $\frac{DR_L+A}{BR_L+C}$  4. $\frac{B+AR_L}{D+CR_L}$
    URL: https://ec.gateoverflow.in/2378/gate-ece-2006-question-30. Expected (ours): 4.
32. **GATE ECE 1991 Q1.4.** Two two-port networks are connected in cascade. The combination is to be represented as a single two-port network. The parameters of the network are obtained by multiplying the individual
    1. $z$-parameter matrix  2. $h$-parameter matrix  3. $y$-parameter matrix  4. ABCD parameter matrix
    URL: https://ec.gateoverflow.in/1855/gate-ece-1991-question-1-4. Expected (ours): 4.

### B. Electronics Circuits and Systems

#### B1. NEC official AExE Model Question (Nov 2025)
Source: [ec1_nec_aexe2025] (URL in A1). Type: **NEC-licence (official model)**. No key. The "Expected" lines are ours.

33. **Q4.** EEPROM has drain and floating gate gap of …..
    a) 5 nm  b) 10 nm  c) 12 nm  d) 15 nm
    Expected (ours): b (the FLOTOX tunnel oxide is about 10 nm). Low confidence: this is a textbook-specific number.
34. **Q6.** UHF frequency signal can be amplified using:
    a) Class A amplifier  b) Class AB amplifier  c) Class C amplifier  d) Class B amplifier
    Expected (ours): c (tuned RF power amplification is class C). Ambiguous: a small-signal UHF stage is class A.
35. **Q61.** A .............. oscillator generates electrical oscillation of constant frequency based on the piezoelectric effect.
    a) Hartley  b) RC Phase Shift  c) Crystal  d) Colpitts
    Expected (ours): c.
36. **Q64.** For an n-channel E-MOSFET, Vth=5V, what is the condition to turn on the device?
    a) VDS>5V  b) VGS<5V  c) VGS>5V  d) VDS = 5V
    Expected (ours): c.

#### B2. NEC AEEE Model Question (older 60+20 format)
Source: [ec1_utc_aeee] (URL in A2). Type: **NEC-licence (model, re-hosted)**. No key. The "Expected" lines are ours.

37. **Q7.** Which of the following device has negative resistance?
    a) Gas diode  b) Vacuum diode  c) Tunnel diode  d) None of the above
    Expected (ours): c.
38. **Q8.** A MOSFET uses the electric field of a ……………… to control the channel current.
    a) Capacitor  b) Battery  c) Generator  d) None of the above
    Expected (ours): a (the gate–oxide–channel capacitor).
39. **Q9.** An oscillator produces oscillations due to ………..
    a) Positive feedback  b) Negative feedback  c) Partly positive and partly negative feedback  d) Neither positive nor negative feedback
    Expected (ours): a.
40. **Q10.** The noise factor of an ideal amplifier is ………. dB.
    a) 0  b) 0.5  c) 5  d) 10
    Expected (ours): a (F = 1, so NF = 0 dB).
41. **Q11.** Logarithmic amplifiers are used in …….
    a) Adders  b) Dividers  c) Multipliers  d) All of the above
    Expected (ours): d is the usual key. Strictly, log amps serve multipliers and dividers (log, add or subtract, antilog).
42. **Q12.** In standard TTL, the 'totem pole' refers to …..
    a) Multi-emitter input stage  b) The phase splitter  c) Open collector output stage  d) The output buffer
    Expected (ours): d.
43. **Q53.** Input ripple of SMPS is ……………..
    a) High  b) Low  c) Nil  d) Very low
    Expected (ours): a, low confidence. An SMPS draws pulsed (chopped) input current, so input ripple is high unless filtered. No key found.
44. **Q63.** If a transistor connected in a common base configuration has emitter current (IE)= 2mA and base current (IB) = 20µA, then the current gain α will be …..
    a) 0.95  b) 1.98  c) 0.99  d) 0.98
    Expected (ours): c ($I_C = 1.98$ mA; $\alpha = 1.98/2 = 0.99$).
45. **Q64.** A low pass filter in phase-locked loop ……….
    a) Improves low frequency noise  b) Removes high frequency noise  c) Tracks the voltage changes  d) Changes the input frequency
    Expected (ours): b.
46. **Q69.** For a 12-bit ADC with voltage range of 0-5 V, what will be the resolution?
    a) 2.44mV  b) 0.416mV  c) 2.4mV  d) 1.22mV
    Expected (ours): d ($5/2^{12} = 1.22$ mV).

#### B3. NEC ECIE Model Question (older 60+20 format, Scribd)
Source: [ec1_scribd_ecie] (URL in A3). Type: **NEC-licence (model, unofficial upload)**. No key. The "Expected" lines are ours.

47. **Q4.** The output V-I characteristics of enhancement type MOSFET has
    a. Only an ohmic region  b. Only a Saturation region  c. An ohmic region at low voltage value and a saturation region at high voltage.  d. A saturation region at low voltage value and a saturation region at high voltage.
    Expected (ours): c.
48. **Q5.** Regarding to various types of oscillators
    a. LC oscillators are more stable than crystal oscillators.  b. Crystal oscillators have high Q  c. Phase shift oscillator has the widest range of frequency.  d. Wien Bridge oscillator is used when a single frequency oscillator is required
    Expected (ours): b.
49. **Q6.** A push pull amplifier is a
    a. Power amplifier  b. Voltage amplifier  c. Current amplifier  d. Both current and voltage amplifier
    Expected (ours): a.
50. **Q61.** In a transistor amplifier, if $\beta = 100$, then the value of $\alpha$ is: **[restored]** (the decoded text reads "if 1{h}100, then the value of . is")
    a. 0.99  b. 1.01  c. 101  d. 99
    Expected (ours): a ($\alpha = \beta/(1+\beta) = 0.990$).
51. **Q62.** If the line frequency is 60Hz, the output frequency of a bridge rectifier is.
    a. 30Hz  b. 60Hz  c. 120Hz  d. 240Hz
    Expected (ours): c.

#### B4. NEC licence: memory-based, BCT Mangsir 2080
Source: [ec1_scribd_bct2080] (URL in A4), also [ec1_studocu_bct2080] and [ec1_scribd_necrecall2080]. Type: **NEC-licence (memory-based, coaching compilation)**. Answers are the source's.

52. Q: Which of the following is a stable filter? a) RC filter b) LC filter c) Crystal oscillator d) Op-amp filter. **A: Crystal oscillator.**
53. Q: What is a key function of CMOS technology? a) High speed b) Low power consumption c) High storage capacity d) High heat dissipation. **A: Low power consumption.**
54. Q: In a class B amplifier, what happens to voltage gain and impedance when capacitance is added to the emitter terminal? a) Both voltage gain and impedance increase b) Voltage gain increases, impedance decreases c) Voltage gain decreases, impedance increases d) Both voltage gain and impedance decrease. **A: a.** Caution: the recall is garbled. The textbook fact is that an emitter bypass capacitor (in a CE class-A stage) raises the voltage gain and lowers the input impedance, which is option b.
55. Q: In which region of a positively biased circuit does the Q-point typically lie? a) Saturation b) Active c) Cut-off d) Center. **A: d) Center.** (The raw recall lists the options as "saturation, cutoff, center".)
56. Q: How many transistors are used in Class A amplifiers? a) 1 b) 2 c) 3 d) 4. **A: a) 1.** Repeated in the 2082 set (item 61) and in the Yashi chapter-wise set [ec1_studocu_yashi_cw].
57. Q: How many resonance frequencies does a crystal typically have? a) 1 b) 2 c) 3 d) 4. **A: b) 2** (series and parallel).
58. Q: What is the formula for no-load voltage gain of a BJT in fixed bias configuration? a) $-\beta(R_C/r_e)$ b) $\beta(R_C/r_e)$ c) $-(R_C/r_e)$ d) $(\beta/R_C)r_e$ **[restored]**. **A: a.** Caution: with $r_e$ the small-signal emitter resistance, the textbook result is $A_v = -R_C/r_e$ (option c); $-\beta R_C/r_e$ only holds if "re" means $\beta r_e$. The source key is doubtful.
59. 15. For an ideal operational amplifier in a closed-loop configuration with negative feedback, which of the following statements is true? A) The input impedance is zero, and the output impedance is infinite. B) The output voltage is determined by the input impedance and the load resistance. C) The voltage difference between the inverting and non-inverting inputs is zero. D) The current flowing into the inverting input is equal to the current flowing into the non-inverting input. **A: C.**
60. Q: What type of oscillator is a Wien bridge oscillator? a) High-frequency oscillator b) Low-frequency oscillator c) Medium-frequency oscillator d) Voltage-controlled oscillator. **A: b.** (The raw recall reads "Wein bridge oscillator is which type?( LHF , UHF etc)".)

#### B5. NEC licence: memory-based, Poush 2082
Source: [ec1_scribd_nec2082] (URL in A5). Type: **NEC-licence (memory-based)**. Answers are the source's ✔ marks.

61. **41.** How many transistors are used in a Class A amplifier? A. Two B. Three C. One D. Four. **✔ C.**
62. **42.** Why is biasing done in a BJT? A. Increase power B. Maintain active region C. Reduce noise D. Increase gain. **✔ B.**
63. **43.** Efficiency of Class A amplifier is approximately: A. 25% B. 30% C. 50% D. 75%. **✔ B (30%).** Caution: the source key is wrong by the textbook. Maximum efficiency is 25% (series-fed resistive load) or 50% (transformer-coupled). Treat A (25%) as the expected answer.

#### B6. NEC licence: Yashi Academy, "NEC Electronics, Communication, and Information Engg Past Questions"
Source: [ec1_scribd_yashi_ecie], https://www.scribd.com/document/974432355. Type: **NEC-licence (memory-based, coaching compilation)**. Answers ("Correct Answer") are the source's.

64. Which amplifier class offers the highest efficiency but also suffers from the greatest amount of distortion? A) Class A B) Class B C) Class C D) Class AB. **Correct Answer: C.**
65. A square wave generator built with an op-amp is an example of what type of circuit? A) Astable multivibrator B) Bistable multivibrator C) Schmitt trigger D) Differentiator. **Correct Answer: A.**

#### B7. Nepal Telecom (NTC) Level-7 model written question, Part I
Source: [ec1_engghall_ntcmodel], https://engineeringhallblog.wordpress.com/2017/09/05/nepal-telecom-nepal-doorsanchar-company-ltd-model-written-question/. Type: **PSC/NTC (model)**. No key. The "Expected" lines are ours.

66. **8.** First layer in an IC is made up of ______________. (a) P-type silicon substrate (b) n-type material (c) Thin SiO2 layer (d) An aluminum layerPhoto. Expected (ours): a.
67. **10.** COMS uses only (a) Bipolar transistor (b) JFETs (c) MOSFTs (d) DTL. Expected (ours): c.
68. **21.** 1k, 1watt resistor can safely carry current of ………… a. 20mA b. 30mA c. 40mA d. 50mA. Expected (ours): b ($I = \sqrt{P/R} = 31.6$ mA; 30 mA is the largest safe option).

#### B8. GATE EC: op-amps and data converters
Type: **GATE (EC)**. Op-amp items are from the GeeksforGeeks quiz "GATE EC || ANALOG ELECTRONIC || OPERATIONAL AMPLIFIER || PYQS (2000–2025)" [ec1_gfg_opamp], https://www.geeksforgeeks.org/quizzes/gate-ecanalog-electronicoperational-amplifierpyqs2000-2025/ (the quiz shows no key in its text, so the answers are ours). Figure-based items in that quiz were dropped. ADC items are from ec.gateoverflow.in [ec1_goec].

69. **GATE 2004 EC (1 mark).** An ideal op-amp is an ideal
    A voltage controlled current source.  B voltage controlled voltage source.  C current controlled current source.  D current controlled voltage source.
    Expected (ours): B.
70. **GATE 2002 EC (1 mark).** A 741 -type op-amp has a gain-bandwidth product of 1 MHz. A non-inverting amplifier using this op-amp and having a voltage gain of 20 dB will exhibit a -3 dB bandwidth of
    A 50 kHz  B 100 kHz  C 1000/17 kHz  D 1000/7.07 kHz
    Expected (ours): B (gain 10, so 1 MHz/10).
71. **GATE 2001 EC (2 marks).** An amplifier using an op-amp with a slew-rate SR = 1 V/μsec has a gain of 40 dB. If this amplifier has to faithfully amplify sinusoidal signals from dc to 20 kHz without introducing any slew-rate induced distortion, then the input signal level must not exceed
    A 795 mV  B 395 mV  C 79.5 mV  D 39.5 mV
    Expected (ours): C ($V_{o,peak} \le SR/(2\pi f) = 7.96$ V; divided by gain 100 gives 79.6 mV).
72. **GATE 2001 EC (2 marks).** The ideal OP-AMP has the following characteristics
    A Ri = ∞, A = ∞, R0 = 0  B Ri = 0, A = ∞, R0 = 0  C Ri = ∞, A = ∞, R0 = ∞  D Ri = 0, A = ∞, R0 = ∞
    Expected (ours): A.
73. **GATE 2000 EC (1 mark).** The most commonly used amplifier in sample and hold circuits is
    A a unity gain inverting amplifier.  B a unity gain non-inverting amplifier.  C an inverting amplifier with a gain of 10.  D an inverting amplifier with a gain of 100.
    Expected (ours): B (voltage follower buffer).
74. **GATE ECE 2000 Q1.18.** The number of comparators in a $4$ bit flash ADC is
    1. $4$  2. $5$  3. $15$  4. $16$
    URL: https://ec.gateoverflow.in/3153/gate-ece-2000-question-1-18. Expected (ours): 3 ($2^n - 1$).
75. **GATE ECE 1996 Q1.12.** A $12$-bit ADC is operating with a $1\ \mu$sec clock period and the total conversion time is seen to be $14\ \mu$sec. The ADC must be of the
    1. Flash type  2. counting type  3. integrating type  4. successive approximation type
    URL: https://ec.gateoverflow.in/2441/gate-ece-1996-question-1-12. **Answer (site key): D** (successive approximation; about n + 2 clocks).
76. **GATE ECE 2023 Q21 (NAT).** The signal-to-noise ratio SNR of an ADC with a full-scale sinusoidal input is given to be $61.96$ dB. The resolution of the ADC is_____________bits (rounded off to the nearest integer).
    URL: https://ec.gateoverflow.in/3539/gate-ece-2023-question-21. **Answer (site key): 10** ($(61.96 - 1.76)/6.02 = 10$).

### C. Communication Systems

#### C1. NEC official AExE Model Question (Nov 2025)
Source: [ec1_nec_aexe2025] (URL in A1). Type: **NEC-licence (official model)**. No key. The "Expected" lines are ours.

77. **Q38.** What is the minimum bandwidth required for a signal with a data rate of 10 Mbps using binary phase shift keying (BPSK)?
    a) 5 MHz  b) 10 MHz  c) 20 MHz  d) 40 MHz
    Expected (ours): b (Nyquist minimum $B = R_b$ for BPSK). Note: null-to-null bandwidth is $2R_b$ = 20 MHz, so some keys give c.
78. **Q39.** What is the modulation index of an AM signal with a carrier amplitude of 10 V and a modulating signal with a peak-to-peak amplitude of 2 V?
    a) 0.2  b) 0.4  c) 0.6  d) 0.8
    Expected (ours): strictly $m = A_m/A_c = 1/10 = 0.1$, which is not an option. The setter evidently used 2 V/10 V, so the intended key is a. Flawed item.
79. **Q40.** Source coding is a technique ………………..
    a) To encode the information in a communication system  b) To reduce the number of bits required to represent a source signal  c) To reduce the noise in a communication channel  d) To increase the bandwidth of a communication channel
    Expected (ours): b.
80. **Q41.** Which of the following is not a type of error correction code?
    a) Hamming Code  b) Convolutional Code  c) Reed-Solomon Code  d) Checksum
    Expected (ours): d (a checksum only detects errors).
81. **Q42.** What is the power spectral density of a random process?
    a) The Fourier transform of the autocorrelation function  b) The Fourier transform of the probability density function  c) The cross-correlation between the process and a delayed version of itself  d) The mean value of the process
    Expected (ours): a (Wiener–Khinchin).
82. **Q49.** Which type of noise is caused by sudden, sharp disturbances in the transmission medium?
    a) Thermal noise  b) Impulse noise  c) Cross-talk  d) White noise
    Expected (ours): b.
83. **Q51.** Which of the following is a characteristic of spread spectrum signals?
    a) They are narrowband signals  b) They have a high-power density  c) They have a low signal-to-noise ratio  d) They are easy to intercept and jam
    Expected (ours): c (low PSD, can sit below the noise floor).
84. **Q87.** How many frequencies are used in PSK?
    (a) 4  (b) 2  (c) 1  (d) 0
    Expected (ours): c.
85. **Q88.** What is the effect of the Hilbert Transform on a sinusoidal signal?
    (a) Shifts the phase by +90° or -90°  (b) Doubles the amplitude  (c) Converts it to a square wave  (d) Eliminates the signal
    Expected (ours): a ($-90°$ for positive frequencies).
85b. *(not counted separately; included for completeness of the comm block)* **Q90.** The white noise spectral density (a) Changes with frequency (b) Changes with amplitude (c) Changes with bandwidth (d) Remains constant. Expected (ours): d.
86. **Q95.** In the process of ideal sampling, which condition must be satisfied to avoid aliasing and allow perfect reconstruction of the original signal?
    (a) Sampling frequency must be equal to the signal frequency  (b) Sampling frequency must be greater than twice the highest frequency of the signal  (c) Sampling frequency must be lower than the average signal frequency  (d) Sampling must be performed only at zero-crossings of the signal
    Expected (ours): b.
87. **Q97.** A spread spectrum signal occupies 3 MHz bandwidth with a data rate of 12 kbps. The processing gain is:
    (a) 20 dB  (b) 21dB  (c) 24 dB  (d) 27 dB
    Expected (ours): c ($3\times10^6/12\times10^3 = 250$, which is 24 dB).

#### C2. NEC AEEE Model Question (older 60+20 format)
Source: [ec1_utc_aeee] (URL in A2). Type: **NEC-licence (model, re-hosted)**. No key. The "Expected" lines are ours.

88. **Q37.** In an analog communication, a unit impulse response of a causal system is …… for t<0.
    a) 0  b) 1  c) Infinite  d) -1
    Expected (ours): a.
89. **Q43.** Which modulation is used in microwave band?
    a) Amplitude modulation  b) Pulse modulation  c) Frequency modulation  d) Phase modulation
    Expected (ours): c (analog microwave links were FM). Ambiguous.
90. **Q44.** Thermal noise is independent of ………………
    a) Boltzmann's constant  b) Temperature  c) Bandwidth  d) Centre frequency
    Expected (ours): d ($P_n = kTB$).
91. **Q45.** …………………………. is mostly preferred for telegraphy.
    a) Single tone modulation  b) On-off keying  c) Frequency shift keying  d) Pulse code modulation
    Expected (ours): b (CW/OOK Morse telegraphy). Some keys give c (radio-teletype FSK).
92. **Q46.** The process of converting the analog sample into discrete form is called ………….
    a) Quantization  b) Sampling  c) Multiplexing  d) Modulation
    Expected (ours): a.
93. **Q47.** Which of the following is not a property of block code?
    a) Linearity  b) Systematic  c) Cyclic  d) Non-linearity
    Expected (ours): d.
94. **Q50.** What is the purpose of impedance matching in transmission lines?
    a) To reduce signal reflection  b) To increase signal reflection  c) To reduce signal attenuation  d) To increase signal attenuation
    Expected (ours): a.
95. **Q75.** In a digital communication system, the bit rate is 5000 bps and each symbol represent 4 bits. What is the baud rate in symbols per second?
    a. 1000  b. 1250  c. 2000  d. 5000 (symbols per second)
    Expected (ours): b.
96. **Q76.** A data communication system has a bandwidth of 10 MHz and uses 8-level pulse amplitude modulation (PAM) with each level representing 2 bits. What is the maximum data rate that can be achieved?
    a. 20 Mbps  b. 40 Mbps  c. 50 Mbps  d. 60 Mbps
    Expected (ours): d by Nyquist ($2B\log_2 8 = 60$ Mbps). The stem is inconsistent (8 levels carry 3 bits, not 2); if "2 bits" is taken literally, $2B \times 2 = 40$ Mbps (b). Flawed item.

#### C3. NEC ECIE Model Question (older 60+20 format, Scribd)
Source: [ec1_scribd_ecie] (URL in A3). Type: **NEC-licence (model, unofficial upload)**. No key. The "Expected" lines are ours.

97. **Q33.** Which modulation technique is more resistant to amplitude noise, making it suitable for high-quality audio transmission?
    a. AM  b. FM  c. PM  d. Both AM and FM
    Expected (ours): b.
98. **Q34.** What is the primary drawback of quantization in data communication?
    a. It increases data accuracy.  b. It introduces quantization error.  c. It improves signal-to-noise ratio.  d. It has no impact on data transmission.
    Expected (ours): b.
99. **Q35.** What unit is typically used to express Power Spectral Density (PSD)?
    a. Watts per Hertz (W/Hz)  b. Watts per second (W/s)  c. Hertz per watt (Hz/W)  d. Watts per radian (W/rad)
    Expected (ours): a.
100. **Q52.** What is the data transfer rate of a single B-channel in Basic Rate Interface (BRI) ISDN?
    a. 64 Kbps  b. 128 Kbps  c. 256 Kbps  d. 384 Kbps
    Expected (ours): a.
101. **Q71.** The percentage of saving in power of 100% modulated suppressed carrier AM signal is:
    a. 100%  b. 66.66%  c. 150%  d. 50%
    Expected (ours): b ($P_c/P_t = 1/(1 + m^2/2) = 2/3$).
102. **Q72.** VHF waves travel as:
    a. Space wave  b. Sky wave  c. Ground wave  d. Surface wave
    Expected (ours): a.
103. **Q77.** During a hard handover, what happens to the connection with the old base station before establishing a connection with the new base station?
    a. Both connections exist simultaneously  b. The old connection is dropped before the new connection is established.  c. The new connection is established before dropping the old one.  d. The new connection is established instantly without affecting the old one.
    Expected (ours): b.

#### C4. NEC memory-based and NTC
104. (BCT 2080, [ec1_scribd_bct2080]; **NEC-licence, memory-based**) Q: What is the main advantage of using optical fiber for communication? Options: a) Low cost b) Easy installation c) High bandwidth and low signal loss d) Compatibility with older systems. **A: c.**
105. (NTC Level-7 model, [ec1_engghall_ntcmodel]; **PSC/NTC model**) **13.** ………………………is that type communication in which message or information signal to be transmitted is analog in nature. (a)Analog communication (b) satellite communication (c )digital communication (d) mobile communication. Expected (ours): a.

#### C5. GATE EC: analog and digital communication
Type: **GATE (EC)**. Text from ec.gateoverflow.in [ec1_goec] unless noted. Where the page shows "Answer:", that is the site key; otherwise the answer is ours.

106. **GATE ECE 2000 Q2.20.** In an FM system, a carrier of $100$ MHz is modulated by a sinusoidal signal of $5$ kHz. The bandwidth by Carson's approximation is $1$ MHz. If $y(t)=(\text{modulated waveform})^{3}$, then by using Carson's approximation, the bandwidth of $y(t)$ around $300$ MHz and the spacing of spectral components are, respectively.
    1. $3$ MHz, $5$ kHz  2. $1$ MHz, $15$ kHz  3. $3$ MHz, $15$ kHz  4. $1$ MHz, $5$ kHz
    URL: https://ec.gateoverflow.in/3126/gate-ece-2000-question-2-20. Expected (ours): 1 ($\Delta f$ = 495 kHz becomes 1485 kHz; $2(1485 + 5) \approx 3$ MHz; tone spacing stays 5 kHz).
107. **GATE ECE 2002 Q2.18.** An angle-modulated signal is given by $s(t)=\cos 2\pi(2\times10^{6}t+30\sin150t+40\cos150t)$. The maximum frequency and phase deviations of $s(t)$ are
    1. $10.5$ kHz, $140\pi$ rad  2. $6$ kHz, $80\pi$ rad  3. $10.5$ kHz, $100\pi$ rad  4. $7.5$ kHz, $100\pi$ rad
    URL: https://ec.gateoverflow.in/2915/gate-ece-2002-question-2-18. Expected (ours): 4 (the combined amplitude is 50; phase deviation $2\pi \cdot 50 = 100\pi$; frequency deviation $50 \times 150 = 7.5$ kHz).
108. **GATE ECE 2014 Set 3 Q23.** Consider an FM signal $f(t)=\cos[2\pi f_c t+\beta_1\sin2\pi f_1t+\beta_2\sin2\pi f_2t]$. The maximum deviation of the instantaneous frequency from the carrier frequency $f_c$ is
    1. $\beta_1f_1+\beta_2f_2$  2. $\beta_1f_2+\beta_2f_1$  3. $\beta_1+\beta_2$  4. $f_1+f_2$
    URL: https://ec.gateoverflow.in/516/gate-ece-2014-set-3-question-23. Expected (ours): 1.
109. **GATE ECE 2011 Q27.** A message signal $m(t)=\cos2000\pi t+4\cos4000\pi t$ modulates the carrier $c(t)=\cos2\pi f_ct$ where $f_c=1$ MHz to produce an AM signal. For demodulating the generated AM signal using an envelope detector, the time constant RC of the detector circuit should satisfy
    1. $0.5\text{ ms}<RC<1\text{ ms}$  2. $1\ \mu\text{s}\ll RC<0.5\text{ ms}$  3. $RC\ll1\ \mu\text{s}$  4. $RC\gg0.5\text{ ms}$
    URL: https://ec.gateoverflow.in/1780/gate-ece-2011-question-27. Expected (ours): 2 ($1/f_c \ll RC < 1/W$, with W = 2 kHz).
110. **GATE ECE 2014 Set 4 Q23 (NAT).** In a double side-band (DSB) full carrier AM transmission system, if the modulation index is doubled, then the ratio of total sideband power to the carrier power increases by a factor of __________.
    URL: https://ec.gateoverflow.in/581/gate-ece-2014-set-4-question-23. **Answer (site key): 4** (range 3.95–4.05).
111. **GATE ECE 2014 Set 2 Q23 (NAT).** Consider sinusoidal modulation in an AM system. Assuming no overmodulation, the modulation index ($\mu$) when the maximum and minimum values of the envelope, respectively, are $3$ V and $1$ V, is ___________.
    URL: https://ec.gateoverflow.in/451/gate-ece-2014-set-2-question-23. Expected (ours): 0.5 ($(3-1)/(3+1)$).
112. **GATE ECE 2008 Q72.** A speech signal, band limited to $4$ kHz and peak voltage varying between $+5$ V and $-5$ V, is sampled at the Nyquist rate. Each sample is quantized and represented by $8$ bits. Assuming the signal to be uniformly distributed between its peak to peak value, the signal to noise ratio at the quantizer output is
    1. $16$ dB  2. $32$ dB  3. $48$ dB  4. $64$ dB
    URL: https://ec.gateoverflow.in/2107/gate-ece-2008-question-72. **Answer (site key): C** ($6n = 48$ dB).
113. **GATE ECE 2009 Q55.** The amplitude of a random signal is uniformly distributed between $-5$ V and $5$ V. If the signal to quantization noise ratio required in uniformly quantizing the signal is $43.5$ dB, the step size of the quantization is approximately
    1. $0.0333$ V  2. $0.05$ V  3. $0.0667$ V  4. $0.10$ V
    URL: https://ec.gateoverflow.in/1970/gate-ece-2009-question-55. Expected (ours): 3 (signal power $100/12$; noise $\Delta^2/12$; $100/\Delta^2 = 10^{4.35}$ gives $\Delta = 0.0668$ V).
114. **GATE ECE 2011 Q15.** An analog signal is band-limited to $4$ kHz, sampled at the Nyquist rate and the samples are quantized into $4$ levels. The quantized levels are assumed to be independent and equally probable. If we transmit two quantized samples per second, the information rate is
    1. $1$ bit/sec  2. $2$ bits/sec  3. $3$ bits/sec  4. $4$ bits/sec
    URL: https://ec.gateoverflow.in/1792/gate-ece-2011-question-15. Expected (ours): 4.
115. **GATE ECE 2016 Set 1 (1 mark, NAT).** A superheterodyne receiver operates in the frequency range of 58 MHz − 68 MHz. The intermediate frequency $f_{IF}$ and local oscillator frequency $f_{LO}$ are chosen such that $f_{IF} \le f_{LO}$ **[restored]**. It is required that the image frequencies fall outside the 58 MHz − 68 MHz band. The minimum required $f_{IF}$ (in MHz) is ________
    Source: ExamSide [ec1_examside_analogcomm], https://questions.examside.com/past-years/gate/question/a-super-heterodyne-receiver-operates-in-the-frequency-range-gate-ece-2016-set-1-marks-1-5a109b7178762.htm (math was stripped in extraction). Expected (ours): 5 MHz ($f_{image} = f_s + 2f_{IF} > 68$ for $f_s = 58$).
116. **GATE ECE 2016 Set 3 (1 mark, NAT).** For a superheterodyne receiver, the intermediate frequency is 15 MHz and the local oscillator frequency is 3.5 GHz. If the frequency of the received signal is greater than the local oscillator frequency, then the image frequency (in MHz) is _________.
    Source: [ec1_examside_analogcomm], https://questions.examside.com/past-years/gate/question/for-a-superheterodyne-receiver-the-intermediate-frequency-is-gate-ece-2016-set-3-marks-1-5a109d2c26595.htm. Expected (ours): 3485 ($f_s = 3515$; image $= f_{LO} - f_{IF}$).

<!-- GROUP C END -->


---

## High-yield formulas & facts

Standard textbook results, collected for the book. They are not copied from the sources above. Where conventions differ between textbooks (DAC resolution, BPSK bandwidth), both versions are given, because the NEC model sets have no answer keys.

### 1. Electrical circuits and systems

**Ohm, KCL, KVL, network basics**
- KCL: $\sum i = 0$ at a node (conservation of charge). KVL: $\sum v = 0$ round a loop (conservation of energy). Nodal analysis uses KCL; mesh analysis uses KVL.
- Series: $R = \sum R_i$. Parallel: $1/R = \sum 1/R_i$. Two in parallel: $R_1R_2/(R_1+R_2)$. Voltage divider: $V_1 = V R_1/(R_1+R_2)$. Current divider: $I_1 = I R_2/(R_1+R_2)$.
- Star–delta: $R_Y = R_aR_b/(R_a+R_b+R_c)$, and for equal arms $R_Y = R_\Delta/3$. Delta to star the other way: $R_\Delta = R_Y \times 3$ for equal arms.
- Terminal voltage $V = E - Ir$, so it is less than the emf when the source delivers current.
- Superposition holds only for linear, bilateral networks. It finds voltages and currents, **not power** (power is quadratic). Turn off a voltage source by shorting it and a current source by opening it.
- A bilateral element has the same V–I behaviour in both directions (R, L, C). A diode is unilateral.

**Thevenin, Norton, maximum power transfer**
- $V_{th}$ is the open-circuit voltage. $R_{th}$ is found with independent sources off, or as $V_{oc}/I_{sc}$ (this is the method when dependent sources are present). $I_N = V_{th}/R_{th}$.
- DC: $R_L = R_{th}$ gives $P_{max} = V_{th}^2/(4R_{th})$, at **50 % efficiency** with respect to the Thevenin source.
- AC: $Z_L = Z_{th}^*$ (an inductive $Z_{th}$ needs a capacitive load). If only a pure resistance $R_L$ is allowed: $R_L = |Z_{th}|$.

**AC and 1-phase / 3-phase power**
- Sine: $V_{rms} = V_m/\sqrt2$; $V_{avg}$ (half cycle) $= 2V_m/\pi = 0.637V_m$. Form factor = rms/avg = 1.11. Peak (crest) factor = peak/rms = 1.414. Square wave: FF = CF = 1. Triangle: FF = 1.155, CF = $\sqrt3$.
- Nameplate AC ratings (230 V, etc.) are rms values.
- $X_L = 2\pi fL$ rises with frequency; $X_C = 1/(2\pi fC)$ falls with frequency.
- $S = VI^* = P + jQ$; $P = VI\cos\phi$ (W); $Q = VI\sin\phi$ (VAR); $|S| = VI$ (VA). Power factor $\cos\phi = P/|S| = R/|Z|$, with a maximum of 1 (also 1 in DC). Lagging pf means an inductive load ($+jQ$); leading pf means a capacitive load ($-jQ$).
- Parallel RL with $R = X_L$: the current lags by 45°. Series RL with $R = X_L$: $Z = \sqrt2R\angle45°$.
- Balanced star: $V_L = \sqrt3V_{ph}$, $I_L = I_{ph}$. Balanced delta: $V_L = V_{ph}$, $I_L = \sqrt3I_{ph}$. $P = \sqrt3V_LI_L\cos\phi = 3V_{ph}I_{ph}\cos\phi$.
- The same three impedances on the same supply draw **3×** the power in delta compared with star.
- Two-wattmeter method: $P = W_1 + W_2$ and $\tan\phi = \sqrt3(W_1 - W_2)/(W_1 + W_2)$. At pf 0.5 one reading is zero; below 0.5 one reading is negative.

**Resonance, Q, bandwidth**
- Series RLC: $f_0 = 1/(2\pi\sqrt{LC})$. At resonance $Z = R$ (minimum), the current is maximum, and pf = 1. $Q = \omega_0L/R = 1/(\omega_0CR) = (1/R)\sqrt{L/C}$. $V_L = V_C = QV$ (voltage magnification). $BW = f_2 - f_1 = f_0/Q = R/(2\pi L)$, and $f_0 = \sqrt{f_1f_2}$.
- Parallel (tank): impedance and voltage are maximum and the line current is minimum (current magnification $Q$). Ideal parallel RLC: $Q = R/(\omega_0L) = R\sqrt{C/L}$. Practical tank (coil with resistance $r$): $f_0 = \frac{1}{2\pi}\sqrt{\frac1{LC} - \frac{r^2}{L^2}}$ and $Z_{dyn} = L/(Cr)$.
- Below $f_0$ a series RLC is capacitive; above $f_0$ it is inductive. A parallel RLC is the reverse.

**Transients (RL, RC, RLC)**
- $\tau_{RC} = RC$ and $\tau_{RL} = L/R$. Any first-order quantity follows $x(t) = x(\infty) + [x(0^+) - x(\infty)]e^{-t/\tau}$. About 63.2 % of the change happens in $1\tau$ and about 99 % in $5\tau$.
- Capacitor voltage and inductor current cannot jump. At $t = 0^+$ an uncharged C acts as a short and an unfluxed L as an open. At DC steady state C is an open and L is a short.
- Series RLC: $\alpha = R/(2L)$, $\omega_0 = 1/\sqrt{LC}$, $\zeta = \frac R2\sqrt{C/L}$. Parallel RLC: $\alpha = 1/(2RC)$. $\zeta > 1$ is overdamped, $\zeta = 1$ critically damped (series $R = 2\sqrt{L/C}$), and $\zeta < 1$ underdamped with $\omega_d = \sqrt{\omega_0^2 - \alpha^2}$.

**Pole–zero and network functions**
- A system is stable (BIBO) if all poles are in the open LHP. Simple poles on the $j\omega$ axis give marginal stability.
- Minimum phase: all poles **and zeros** in the LHP. A zero in the RHP gives non-minimum phase. An all-pass function has zeros that mirror its poles.
- Hurwitz polynomial: all roots have Re ≤ 0, and all coefficients are positive with no missing terms (except for a purely even or odd polynomial). Test: the continued-fraction expansion of the even/odd part ratio has **all positive** quotients.
- LC driving-point functions have simple, alternating poles and zeros on the $j\omega$ axis, with a pole or zero at 0 and at ∞. RC impedance: simple, alternating poles and zeros on the negative real axis, the critical frequency nearest the origin is a pole, and $Z(0) > Z(\infty)$. RL impedance is the dual: nearest the origin is a zero.
- The impulse response of a causal system is 0 for $t < 0$. $H(s)$ is the Laplace transform of $h(t)$.

**Two-port networks**
- Z: $V_1 = z_{11}I_1 + z_{12}I_2$, $V_2 = z_{21}I_1 + z_{22}I_2$ (open-circuit parameters). Y: $I = YV$ with $Y = Z^{-1}$ (short-circuit parameters). h: $V_1 = h_{11}I_1 + h_{12}V_2$, $I_2 = h_{21}I_1 + h_{22}V_2$ (used for BJTs; $h_{11}$ is in Ω and $h_{22}$ in S). ABCD (transmission): $V_1 = AV_2 - BI_2$, $I_1 = CV_2 - DI_2$. A and D are dimensionless, B is in Ω and C in S.
- **Reciprocity**: $z_{12} = z_{21}$; $y_{12} = y_{21}$; $h_{12} = -h_{21}$; $AD - BC = 1$.
- **Symmetry**: $z_{11} = z_{22}$; $y_{11} = y_{22}$; $\Delta h = h_{11}h_{22} - h_{12}h_{21} = 1$; $A = D$.
- ABCD to others, with $\Delta_T = AD - BC$:
  - $z_{11} = A/C$, $z_{12} = \Delta_T/C$, $z_{21} = 1/C$, $z_{22} = D/C$.
  - $y_{11} = D/B$, $y_{12} = -\Delta_T/B$, $y_{21} = -1/B$, $y_{22} = A/B$.
  - $h_{11} = B/D$, $h_{12} = \Delta_T/D$, $h_{21} = -1/D$, $h_{22} = C/D$.
- Z to ABCD: $A = z_{11}/z_{21}$, $B = \Delta_z/z_{21}$, $C = 1/z_{21}$, $D = z_{22}/z_{21}$.
- Interconnections: series–series adds **Z**; parallel–parallel adds **Y**; series–parallel adds **h**; parallel–series adds **g**; **cascade multiplies ABCD**.
- Input impedance with load $Z_L$: $Z_{in} = (AZ_L + B)/(CZ_L + D)$. Image impedance of a symmetric network: $Z_0 = \sqrt{B/C}$.

### 2. Electronics circuits and systems

**Devices and IC technology**
- BJT: $I_E = I_C + I_B$; $\alpha = I_C/I_E = \beta/(1+\beta)$; $\beta = \alpha/(1-\alpha)$; $r_e = 26\text{ mV}/I_E$.
- Biasing keeps the Q-point in the active region, ideally mid-load-line. Stability factor: fixed bias $S = 1+\beta$ (poor); voltage-divider bias $S \approx 1 + R_{Th}/R_E$ (good).
- JFET: $I_D = I_{DSS}(1 - V_{GS}/V_P)^2$ and $g_m = \frac{2I_{DSS}}{|V_P|}(1 - V_{GS}/V_P)$.
- E-MOSFET conducts only for $V_{GS} > V_{th}$ (n-channel). Saturation: $I_D = k(V_{GS} - V_{th})^2$. Ohmic region at low $V_{DS}$; saturation for $V_{DS} \ge V_{GS} - V_{th}$. The gate is a capacitor (oxide), so the input resistance is very high.
- Negative-resistance devices: tunnel diode, UJT, DIAC.
- CMOS has very low static power (one device is always off). TTL totem-pole is the active-pull-up output stage. Open-collector outputs allow wired-AND.
- Planar IC process: p-type substrate, then oxidation (SiO₂), photolithography, diffusion/implant, then Al metallization.
- EEPROM/flash is a floating-gate MOSFET. Charge moves by Fowler–Nordheim tunnelling through a thin oxide of about 10 nm.

**Op-amp**
- Ideal: $A_{OL} = \infty$, $R_i = \infty$, $R_o = 0$, $BW = \infty$, CMRR $= \infty$, zero offset. It is a VCVS. With negative feedback: virtual short ($v_+ = v_-$) and no input current.
- 741 typical values: $A_{OL} \approx 2\times10^5$, $R_i \approx 2$ MΩ, $R_o \approx 75$ Ω, GBW ≈ 1 MHz, SR ≈ 0.5 V/µs, CMRR ≈ 90 dB.
- Inverting: $A_v = -R_f/R_1$, $R_{in} = R_1$. Non-inverting: $A_v = 1 + R_f/R_1$. Voltage follower: $A_v = 1$ (buffer; used in sample-and-hold).
- Summing: $V_o = -R_f\sum V_i/R_i$. Difference amplifier (matched ratios): $V_o = (R_f/R_1)(V_2 - V_1)$.
- Integrator: $V_o = -\frac1{RC}\int v_i\,dt$. A square-wave input gives a triangle output. For the practical version, $R_f \parallel C$ sets the corner at $f = 1/(2\pi R_fC)$.
- Differentiator: $V_o = -RC\,dv_i/dt$. It is noisy at high frequency, so the practical version adds a series $R$ at the input.
- CMRR $= |A_d/A_{cm}|$, or $20\log_{10}$ of that in dB. $V_o = A_dv_d + A_{cm}v_{cm}$.
- Slew rate: the full-power bandwidth is $f_{max} = SR/(2\pi V_p)$. Equivalently, $V_p \le SR/(2\pi f)$.
- GBW: closed-loop bandwidth $f_{CL} = GBW/A_{CL}$, where $A_{CL}$ is the noise gain $1 + R_f/R_1$.
- Offset: output offset $= (1 + R_f/R_1)V_{io} + R_fI_B$. Bias-current compensation uses $R_{comp} = R_1 \parallel R_f$ on the + input, after which the error is $R_fI_{io}$.
- Comparator / Schmitt trigger: thresholds $\pm\beta V_{sat}$ with $\beta = R_2/(R_1 + R_2)$, and hysteresis $2\beta V_{sat}$.
- Op-amp astable (square-wave generator): $T = 2RC\ln\frac{1+\beta}{1-\beta}$. 555 astable: $f = 1.44/((R_A + 2R_B)C)$.
- **Instrumentation amplifier** (3 op-amp): $V_o = \left(1 + \frac{2R}{R_G}\right)\frac{R_3}{R_2}(V_2 - V_1)$. One resistor $R_G$ sets the gain. It offers high CMRR and high input impedance. An isolation amplifier has galvanic isolation (transformer, optical or capacitive) between input and output grounds.
- **Log amp**: $V_o = -V_T\ln\left(\frac{V_i}{RI_s}\right)$. **Antilog**: $V_o = -RI_se^{V_i/V_T}$. A multiplier or divider is built as log, then add or subtract, then antilog.
- Precision rectifier: a diode inside the feedback loop removes the 0.7 V drop.
- PLL: phase detector, LPF, then VCO. The LPF removes high-frequency components or noise. Lock range ≥ capture range.

**Power supplies and regulators**
- Half-wave rectifier: $V_{dc} = V_m/\pi$, $I_{rms} = I_m/2$, ripple factor 1.21, η = 40.6 %, PIV $= V_m$, ripple frequency $f$.
- Full-wave rectifier: $V_{dc} = 2V_m/\pi$, ripple factor 0.482, η = 81.2 %, ripple frequency $2f$ (a 60 Hz line gives 120 Hz). PIV $= 2V_m$ for centre-tap and $V_m$ for a bridge.
- Capacitor filter: $V_{r(pp)} \approx I_{dc}/(fC)$ for half-wave and $I_{dc}/(2fC)$ for full-wave. Full-wave ripple factor $r = 1/(4\sqrt3fCR_L)$.
- Zener shunt regulator: $R_s = (V_{in} - V_Z)/(I_Z + I_L)$.
- Line regulation $= \Delta V_o/\Delta V_{in}$. Load regulation $= (V_{NL} - V_{FL})/V_{FL}\times100\%$.
- 78xx is a fixed positive regulator and 79xx a fixed negative one (dropout about 2 V). LM317: $V_o = 1.25(1 + R_2/R_1)$ V.
- Linear regulators run at about 30–60 % efficiency. SMPS run at about 70–95 %, with smaller magnetics (high switching frequency), but they are noisier (EMI, high pulsed input ripple current).

**SMPS (continuous conduction, ideal), duty cycle $D$**
- Buck: $V_o = DV_{in}$, with inductor ripple $\Delta I_L = (V_{in} - V_o)D/(f_sL)$.
- Boost: $V_o = V_{in}/(1 - D)$.
- Buck–boost: $V_o = -DV_{in}/(1 - D)$ (inverted). Ćuk has the same ratio, also inverted.
- Flyback: $V_o = V_{in}\frac{N_2}{N_1}\frac{D}{1-D}$. Forward: $V_o = V_{in}\frac{N_2}{N_1}D$.

**Thyristors and power electronics**
- SCR: PNPN with three junctions and terminals A, K and G. Turn-on: gate pulse (normal), forward breakover voltage, $dv/dt$, temperature or light (LASCR). Once latched, the gate loses control. Latching current > holding current.
- SCR turn-off: reduce the anode current below $I_H$ (natural/line or forced commutation).
- TRIAC is a bidirectional SCR used in AC power control. DIAC is a bidirectional trigger diode. GTO can be turned off by the gate. IGBT has MOS input with BJT conduction.
- UJT: $V_P = \eta V_{BB} + V_D$. The relaxation oscillator has $T \approx RC\ln\frac1{1-\eta}$.
- Controlled rectifiers, R load: half-wave $V_{dc} = \frac{V_m}{2\pi}(1 + \cos\alpha)$; full-wave $V_{dc} = \frac{V_m}\pi(1 + \cos\alpha)$. Fully controlled with highly inductive load: $V_{dc} = \frac{2V_m}\pi\cos\alpha$ (inverts for α > 90°).

**Amplifiers (untuned and tuned)**
- CE: $A_v = -R_C/r_e$ (or $-\beta R_C/r_\pi$). It has a 180° phase shift and is the most common stage. An emitter bypass capacitor raises the gain and lowers $Z_{in}$.
- CC (emitter follower): $A_v \approx 1$, high $Z_{in}$, low $Z_o$. CB: high $A_v$, $A_i \approx \alpha < 1$, low $Z_{in}$, good high-frequency response.
- Darlington: $\beta \approx \beta_1\beta_2$.
- Power amplifier classes by conduction angle and maximum efficiency:
  - A: 360°, one transistor, 25 % (series-fed) or 50 % (transformer-coupled).
  - B: 180°, push-pull pair, 78.5 %, with crossover distortion.
  - AB: between 180° and 360°, about 50–78 %.
  - C: below 180°, tuned RF amplifiers, can exceed 90 %, highest distortion.
  - D: switching (PWM), above 90 %.
- Multistage: total gain is the product of stage gains (the sum in dB). $n$ identical stages: $f_H^{(n)} = f_H\sqrt{2^{1/n} - 1}$ and $f_L^{(n)} = f_L/\sqrt{2^{1/n} - 1}$.
- Miller effect: $C_{in} = C_f(1 - A_v)$.
- Negative feedback: $A_f = A/(1 + A\beta)$. Bandwidth rises by $(1 + A\beta)$ and distortion falls by the same factor. Voltage-series feedback: $Z_{in}\uparrow(1 + A\beta)$, $Z_o\downarrow(1 + A\beta)$.
- Tuned amplifier: $f_0 = 1/(2\pi\sqrt{LC})$ and $BW = f_0/Q$. Single-tuned gives a narrow peak. Double-tuned (critical coupling) gives a flatter passband with steeper skirts. Stagger-tuned stages widen the bandwidth.
- Ideal-amplifier noise factor is F = 1 (NF = 0 dB).

**Oscillators**
- **Barkhausen criterion**: $|A\beta| = 1$ and $\angle A\beta = 0°$ (360°). This needs positive feedback. Start-up needs $|A\beta|$ slightly > 1.
- RC phase shift (three equal RC sections, 60° each): $f = 1/(2\pi RC\sqrt6)$, $\beta = 1/29$, so $|A| \ge 29$.
- Wien bridge: $f = 1/(2\pi RC)$, $\beta = 1/3$ at 0°, so $A \ge 3$ ($R_f = 2R_1$). It is a low-frequency (audio) oscillator.
- Colpitts: $f = 1/(2\pi\sqrt{LC_{eq}})$ with $C_{eq} = C_1C_2/(C_1 + C_2)$, and $h_{fe} \ge C_2/C_1$. Clapp adds a series $C_3$ for better stability.
- Hartley: $f = 1/(2\pi\sqrt{(L_1 + L_2 + 2M)C})$.
- Crystal (piezoelectric) has **two** resonances. Series: $f_s = 1/(2\pi\sqrt{L_mC_m})$. Parallel: $f_p = f_s\sqrt{1 + C_m/C_0} > f_s$, and $f_s$ and $f_p$ are very close. Q is about 10⁴–10⁶, which makes it the most frequency-stable choice.
- Frequency stability ranking: crystal > LC > RC.

**Data converters**
- DAC resolution (step) $= V_{FS}/(2^n - 1)$ if $V_{FS}$ is the maximum output, or $V_{ref}/2^n$ if $V_{FS}$ is the reference range. % resolution $= 100/(2^n - 1)$. Check which convention the options use (12-bit, 5 V gives 1.22 mV either way).
- R-2R ladder: $V_o = -V_{ref}\,D/2^n$. It needs only two resistor values. Binary-weighted DACs need a wide spread of resistor values.
- ADC conversion time:
  - Flash: $2^n - 1$ comparators, one clock (fastest).
  - SAR: $n$ clocks, fixed (plus about 1–2 for overhead).
  - Counter (ramp): up to $2^n - 1$ clocks, variable.
  - Tracking ADC: fast once locked.
  - Dual-slope (integrating): slowest (up to about $2^{n+1}$ clocks), best noise and mains rejection, used in DMMs.
- Quantization error is ±½ LSB. Ideal ADC SNR for a full-scale sine: $6.02n + 1.76$ dB.

**Communication circuits**
- Superheterodyne receiver; mixer/frequency converter; envelope (diode) detector; PLL FM demodulator; AGC.
- VHF and UHF RF power stages use class C with a tuned tank.

### 3. Communication systems

**AM**
- $s(t) = A_c[1 + m\cos\omega_mt]\cos\omega_ct$, with $m = A_m/A_c = (V_{max} - V_{min})/(V_{max} + V_{min})$.
- $P_t = P_c(1 + m^2/2)$ and $I_t = I_c\sqrt{1 + m^2/2}$. Multi-tone: $m_t = \sqrt{m_1^2 + m_2^2 + \dots}$. $BW = 2f_m$.
- Sideband power / carrier power $= m^2/2$, so doubling $m$ quadruples it. Efficiency $\eta = m^2/(2 + m^2)$, which is 33.3 % at $m = 1$.
- Power saving at $m = 1$: DSB-SC 66.7 %, SSB-SC 83.3 %. VSB is used for TV video.
- Envelope detector: $1/f_c \ll RC \ll 1/W$. No diagonal clipping if $RC \le \sqrt{1 - m^2}/(m\omega_m)$.

**FM and PM**
- $\beta = \Delta f/f_m$. Carson's rule: $B = 2(\Delta f + f_m) = 2(\beta + 1)f_m$. NBFM ($\beta \ll 1$): $B \approx 2f_m$.
- FM: $\Delta f = k_fA_m$. PM: $\Delta\phi = k_pA_m$, which gives $\Delta f = k_pA_mf_m$. Instantaneous frequency $f_i = \frac1{2\pi}\frac{d\theta}{dt}$.
- A frequency multiplier ×n multiplies $f_c$, $\Delta f$ and $\beta$ by n, but $f_m$ and line spacing stay the same.
- Total FM power is constant, $A_c^2/2$. The carrier vanishes at $J_0(\beta) = 0$, first at $\beta = 2.405$.
- Broadcast FM: $\Delta f = 75$ kHz, $f_m = 15$ kHz, Carson BW 180 kHz, channel 200 kHz, pre/de-emphasis 75 µs. FM resists amplitude noise (limiter), and its SNR rises with $\beta^2$ (about $3\beta^2$ over AM).

**Superheterodyne receiver**
- High-side LO: $f_{LO} = f_s + f_{IF}$, giving image $f_{si} = f_s + 2f_{IF}$. In general the image lies $2f_{IF}$ from $f_s$ on the far side of $f_{LO}$.
- Image rejection: $\alpha = \sqrt{1 + Q^2\rho^2}$ with $\rho = f_{si}/f_s - f_s/f_{si}$.
- Standard IFs: AM 455 kHz, FM 10.7 MHz.

**Noise**
- Thermal noise: $P_n = kTB$ and $V_n = \sqrt{4kTBR}$, with $k = 1.38\times10^{-23}$ J/K. It is white (flat PSD $N_0/2$) and independent of the centre frequency.
- Shot noise: $i_n = \sqrt{2qIB}$. Impulse noise comes from sudden spikes (lightning, switching).
- $F = (S/N)_{in}/(S/N)_{out}$ and NF $= 10\log F$ dB. $T_e = (F - 1)T_0$ with $T_0 = 290$ K. A lossy line has $F = L$.
- **Friis**: $F = F_1 + \frac{F_2 - 1}{G_1} + \frac{F_3 - 1}{G_1G_2} + \dots$ The first stage dominates, so use a high-gain, low-NF LNA first.
- PSD is the Fourier transform of the autocorrelation (Wiener–Khinchin), in W/Hz.

**Sampling, PCM, DM**
- Nyquist: $f_s \ge 2f_m$. The Nyquist rate is $2f_m$ and the Nyquist interval $1/(2f_m)$. Undersampling causes aliasing. Ideal reconstruction uses an LPF. Flat-top sampling adds aperture-effect distortion (equalizer $1/\mathrm{sinc}$).
- PCM: $L = 2^n$ levels and $\Delta = V_{pp}/L$. Bit rate $R_b = nf_s$. Minimum (Nyquist) bandwidth is $R_b/2$; with rectangular pulses it is about $R_b$.
- Quantization noise $= \Delta^2/12$. SQNR is $6.02n + 1.76$ dB for a full-scale sine and $6.02n$ dB for a uniformly distributed signal. Each extra bit adds about 6 dB.
- Companding: µ-law (µ = 255, North America/Japan) and A-law (A = 87.6, Europe/Nepal).
- Voice: 8 kHz × 8 bits = 64 kbps (DS0, one ISDN B-channel). T1 = 24 channels, 1.544 Mbps. E1 = 32 slots, 2.048 Mbps. ISDN BRI = 2B + D = 144 kbps.
- Delta modulation: 1 bit per sample. Slope overload is avoided if $\Delta f_s \ge \max|dm/dt| = 2\pi f_mA_m$. Granular noise appears if Δ is too large. ADM adapts Δ.

**Line codes**
- Unipolar NRZ has a DC component and BW ≈ $R_b$. Polar NRZ has BW ≈ $R_b$. RZ needs BW ≈ $2R_b$.
- Bipolar AMI has no DC and BW ≈ $R_b$, with error detection by violations. HDB3 and B8ZS replace long zero runs.
- Manchester has no DC, is self-clocking, needs BW ≈ $2R_b$, and is used in 10 Mbps Ethernet.

**Digital modulation bandwidths (null-to-null; the Nyquist minimum is half)**
- Baud $R_s = R_b/\log_2M$.
- ASK/OOK and BPSK: $B = 2R_b$ null-to-null (Nyquist minimum $R_b$). The NEC key convention is not published, so watch both.
- BFSK: $B \approx |f_1 - f_2| + 2R_b$. It uses two frequencies; PSK uses one.
- QPSK: $B = R_b$ null-to-null, half of BPSK. M-PSK and M-QAM: $B = 2R_b/\log_2M$. Spectral efficiency is $\log_2M$ b/s/Hz at the Nyquist limit.
- OOK/CW is used for telegraphy. QAM changes both amplitude and phase.

**Information and channel capacity**
- $I = \log_2(1/p)$ bits. $H = \sum p_i\log_2(1/p_i)$, with a maximum of $\log_2M$ for equiprobable symbols. Information rate $R = rH$.
- Shannon: $C = B\log_2(1 + S/N)$. As $B \to \infty$, $C \to 1.44S/N_0$. Shannon limit $E_b/N_0 = -1.6$ dB. Noiseless Nyquist: $C = 2B\log_2M$.
- Source coding reduces redundancy (Huffman, Shannon–Fano). Channel coding adds redundancy.
- Error-correcting codes: Hamming, BCH, Reed–Solomon, convolutional. Parity and checksum only detect.
- Minimum distance $d_{min}$ detects $d_{min} - 1$ errors and corrects $\lfloor(d_{min} - 1)/2\rfloor$. Hamming code: $2^r \ge m + r + 1$. Block codes are linear, may be systematic and may be cyclic.

**BER (AWGN, coherent unless stated)**
- BPSK and QPSK: $P_b = Q(\sqrt{2E_b/N_0}) = \frac12\mathrm{erfc}\sqrt{E_b/N_0}$.
- Coherent BFSK and ASK (average energy): $Q(\sqrt{E_b/N_0})$, 3 dB worse.
- DPSK: $\frac12e^{-E_b/N_0}$. Non-coherent FSK: $\frac12e^{-E_b/2N_0}$.

**Other recurring facts**
- Spread spectrum processing gain $= B_{ss}/R_b$ = chip rate / bit rate. It has low PSD and low SNR (can sit below the noise floor) and resists jamming and interception.
- Hilbert transform: −90° for positive frequencies (+90° for negative).
- Propagation: ground wave below about 2 MHz; sky wave 3–30 MHz (HF); space/LOS wave from VHF up. LOS range $d \approx 4.12(\sqrt{h_t} + \sqrt{h_r})$ km with $h$ in metres.
- Transmission lines: $\Gamma = (Z_L - Z_0)/(Z_L + Z_0)$ and VSWR $= (1 + |\Gamma|)/(1 - |\Gamma|)$. Matching removes reflections. Quarter-wave transformer: $Z_0' = \sqrt{Z_{in}Z_L}$.
- Hard handover is break-before-make (GSM). Soft handover is make-before-break (CDMA).
- Optical fibre offers very high bandwidth, low loss and EMI immunity.

---

## Patterns & frequency

The tallies below are from the 116 numbered items above (plus 85b), not from IOE papers, because none were found. The NEC licence content is the closest public match to this syllabus. Items: Electrical Circuits 32 (27 NEC + 5 GATE), Electronics 44 (36 NEC/NTC + 8 GATE), Communication 40 (29 NEC/NTC + 11 GATE).

**Electrical Circuits (IOE weight 5)**
- Maximum power transfer is the single most repeated idea (items 1, 4, 11, 28): the 50 % efficiency question and $Z_L = Z_{th}^*$.
- AC basics come next (rms rating, peak/crest factor, frequency, $X_L/X_C$ vs $f$, RL phase angle; items 3, 9, 12, 15, 18, 21), then power factor and complex power (2, 8, 26, 27, 29).
- Resonance (5, 20, 22): $f_0$ numericals and Q magnification.
- Star–delta (14, 19) and KCL/KVL/superposition concept questions (10, 16, 23).
- Pole–zero and network functions appear only in the AEEE set (6, 7: minimum phase, Hurwitz).
- Two-port questions appear only in GATE (30–32): reciprocity $AD - BC = 1$, ABCD cascade, $Z_{in}$.
- Transients: just one recall item (24, $\tau = L/R$).
- **Style**: one-line definitions and one-step numericals. No figure-based circuits in the NEC sets.

**Electronics Circuit and System (IOE weight 10, the heaviest of the three)**
- Power-amplifier classes and efficiency dominate (items 34, 49, 54, 56, 61, 63, 64). The "How many transistors in class A" item recurs across 2080, 2082 and Yashi. The class A efficiency key is disputed (25 % vs 30 %).
- Oscillators: 6 items (35, 39, 48, 52, 57, 60). These cover crystal (piezoelectric, two resonances, highest stability), Wien (low frequency) and positive feedback.
- BJT α/β and biasing: 44, 50, 55, 58, 62. Devices and MOSFET: 36, 37, 38, 47. IC technology, CMOS and TTL: 33, 42, 53, 66, 67.
- Op-amp: 59, 65, 69–73, mostly ideal properties, slew rate and GBW numericals (GATE).
- Data converters: 46, 74–76 (resolution, flash comparator count, SAR time, $6.02n + 1.76$).
- Thin coverage: power supplies and SMPS (43, 51), log amp (41), PLL (45), noise figure (40).
- **No items found** for instrumentation/isolation amplifiers, thyristors or tuned amplifiers. Their formulas are included above anyway because the IOE syllabus lists them.

**Communication System (IOE weight 4)**
- Digital modulation and rates: BPSK bandwidth, baud, M-ary data rate, PSK frequencies, OOK telegraphy (77, 84, 91, 95, 96).
- Noise and PSD (81, 82, 85b, 90, 99).
- AM (78, 101, 109–111): modulation index, power saving, envelope detector RC.
- FM and Carson (97, 106–108).
- Sampling, quantization and PCM SQNR (86, 92, 98, 112–114).
- Coding (79, 80, 93), spread spectrum processing gain (83, 87), and superhet image frequency (115, 116).
- One-off general-telecom items (ISDN, VHF propagation, handover, fibre, matching) show up in the NEC ECIE/AEEE sets.

**Cross-cutting observations**
- NEC model sets publish no keys, and several items are flawed (78, 96) or ambiguous (8, 11, 34, 77, 89, 91). The book should state the convention it uses (for example Nyquist vs null-to-null bandwidth).
- Memory-based recall keys are sometimes wrong (54, 58, 63). Our corrections are flagged inline.
- Numericals are short and need one formula: $f_0$, $\alpha$ from $\beta$, ADC LSB, baud rate, processing gain in dB, AM index. GATE items are harder (two-step) and are best used as "challenge" questions.

---

## Sources consulted (including dead ends)

Cited sources. Every key below appears in the text and is listed in `ec-circuits-electronics-comm.bib`.
- [ec1_edusanjal_ecsyll] Edusanjal: TU IOE M.Sc. entrance syllabus, EC stream. https://edusanjal.com/post/tu-ioe-msc-entrance-syllabus-for-electronics-and-computer-engineering/
- [ec1_nec_aexe2025] Nepal Engineering Council: Model Question, Electronics and Communication Engineering (AExE), Nov 2025. https://nec.gov.np/uploads/Model%20Question%20Registration/1763714764825_Model%20question%20of%20Electronics%20and%20Communication%20Engineering.pdf
- [ec1_utc_aeee] United Technical College re-host of the NEC Electrical & Electronics (AEEE) model question. https://unitedtechnicalcollege.edu.np/wp-content/uploads/2025/06/NEC-ELEELX.pdf
- [ec1_scribd_ecie] Scribd upload "E-C-IE" (NEC ECIE model question, font-obfuscated). https://www.scribd.com/document/871587873/E-C-IE
- [ec1_scribd_bct2080] Scribd "Computer Engineering Nec Past Questions" (BCT Past Question Collection, TP, Mangsir 2080). https://www.scribd.com/document/929952049/Computer-Engineering-Nec-Past-Questions
- [ec1_studocu_bct2080] Studocu copy of the BCT Mangsir 2080 TP collection. https://www.studocu.com/row/document/pokhara-university/computer-engineering/bct-past-question-collection-tp-for-nec-license-exam-mangshir-2080/122596041
- [ec1_scribd_necrecall2080] Scribd "Nec Past Questions" (raw recall list, NEC licence Mangsir 25/26 2080, BCT). https://www.scribd.com/document/929951045/Nec-Past-Questions
- [ec1_scribd_nec2082] Scribd "Nec 2082 Model Question Paper" (memory-based, Poush 2082). https://www.scribd.com/document/1063433808
- [ec1_scribd_yashi_ecie] Yashi Academy: NEC Electronics, Communication and Information Engg past questions (Scribd). https://www.scribd.com/document/974432355/NEC-Electronics-Comm-and-Info-Engg-Past-Questions
- [ec1_studocu_yashi_cw] Studocu "NEC Computer Engineering Past Questions (Chapter Wise Review)", which carries a Yashi Academy app footer. https://www.studocu.com/row/document/tribhuvan-vishwavidalaya/computer-engineering/nec-computer-engineering-past-questions-chapter-wise-review/144795916. Identification caveat: the text was fetched earlier without its URL being recorded. This URL was matched afterwards by title and heading ("NEC COMPUTER ENGINEERING PAST QUESTIONS (CHAPTER WISE)"). A different Yashi-branded Studocu document exists (…/nec-computer-engineering-past-exam-questions-yashi-academy/151768326).
- [ec1_engghall_ntcmodel] Engineering Hall blog: Nepal Telecom model written question (2017). https://engineeringhallblog.wordpress.com/2017/09/05/nepal-telecom-nepal-doorsanchar-company-ltd-model-written-question/
- [ec1_goec] GATE Overflow for EC (ec.gateoverflow.in). Individual question URLs are given inline. https://ec.gateoverflow.in/
- [ec1_gfg_opamp] GeeksforGeeks quiz: GATE EC Analog Electronics, Operational Amplifier PYQs (2000–2025). https://www.geeksforgeeks.org/quizzes/gate-ecanalog-electronicoperational-amplifierpyqs2000-2025/
- [ec1_examside_analogcomm] ExamSide GATE ECE past questions (analog communication). Individual question URLs are given inline. https://questions.examside.com/past-years/gate/

Dead ends and limitations:
- **No IOE M.Sc. EC entrance past paper or official IOE model set** with circuits, electronics or communication questions was found. IOE does not publish M.Sc. entrance papers, and coaching sites (edusanjal, collegenp-type portals) carry only the syllabus. Everything above is a proxy (NEC licence, NTC, GATE).
- The nec.gov.np original of the AEEE model set was not fetched. The re-host [ec1_utc_aeee] was used instead.
- The Scribd ECIE text [ec1_scribd_ecie] is font-obfuscated. It was decoded by substitution, so Greek letters and sub/superscripts were lost and then restored (flagged **[restored]**).
- Several Scribd NEC uploads show only blurbs or previews behind a login or paywall. Only the visible pages were used.
- GATE items that depend on a figure (circuit diagrams on gateoverflow, GfG and ExamSide) were dropped. ExamSide extraction stripped math, so item 115 was restored by hand.
- GfG quiz text shows no answer key, so op-amp answers are ours.
- No source had items on thyristors, instrumentation/isolation amplifiers, tuned amplifiers or SMPS topology formulas. The formula section covers them from standard textbook results only.
