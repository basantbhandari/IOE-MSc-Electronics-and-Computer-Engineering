# Chapter 10 (Electrical Circuit and System): writer report

File: `chapters/10-circuits.tex`. It is generated from `build/parts/10/theory.tex` and `build/parts/10/qbank.py`
by `build/parts/10/assemble.py`. Numeric checks are in `build/parts/10/verify.py`.

## Final check lines
```
PASS chapters/10-circuits.tex  (92 questions)
OK 10-circuits.pdf  pages=23  big-overfull-boxes=1
```
The target was 40; the chapter has 92 questions.

## Question counts by tag
- External, NEC Licence: 26 in total. That is 2080 recall (`ec1_scribd_bct2080`) 9, 2082 recall (`ec1_scribd_nec2082`) 5,
  AEEE model (`ec1_utc_aeee`) 5, AExE official model (`ec1_nec_aexe2025`) 4 and ECIE model (`ec1_scribd_ecie`) 3.
- External, GATE EC (`ec1_goec`): 5 (2003, 2014 Set 1, 2016 Set 1, 2006, 1991).
- Practice (original): 61.
- Past/Model: 0. The research has no IOE-MSc or coaching items.
- Answer letters: a 20, b 26, c 27, d 19. The longest run is 3.
- Figure stems (circuitikz via `mcqx`): 4, covering nodal analysis, Thevenin, an RL switch and a T-network.

## Subtopics (sections)
1. Basic laws and network analysis: Ohm, KCL/KVL, dividers, star-delta, nodal/mesh, superposition and Millman.
2. Thevenin, Norton and maximum power transfer: DC and AC, dependent sources, efficiency.
3. AC circuits and power: rms, form and crest factors, phasors, complex power, pf correction, 3-phase star/delta, two-wattmeter method.
4. Resonance: series and parallel resonance, Q, bandwidth, the practical tank.
5. Transients and steady state: first-order rule, initial and final conditions, RLC damping.
6. Network functions and pole-zero: stability, minimum phase, Hurwitz/Routh, PR/LC/RC/RL properties, IVT/FVT, sinusoidal steady state.
7. Two-port networks: z/y/h/ABCD, reciprocity and symmetry, conversions, interconnections, Z_in, image impedance.
Each section has a formula box, tip, trap and 2-3 worked examples. The theory runs to about 9 pages.

## Research coverage
All 31 complete circuits items (A1-A6) are included. One item was omitted: item 22, a 2080 raw recall
("in resonance it has ... high impedance, low resistance"). It has no full options or key and does not say whether the circuit is series or parallel.
That concept is covered by practice questions instead.

Edits to source items (each noted in its solution):
- AExE Q62: the source printed (c) and (d) both as "90 deg lagging". We changed (d) to "leading".
- 2082 superposition item: the original option (d) "Resistance" was also not calculable by superposition. We replaced it with "Node voltage" so that only one option is correct.
- AEEE star/delta 3P: we added "(same phase impedances, same supply)" to the stem. The solution explains the ambiguity.
- ECIE MPT ratio: we keep (b) "0.5 or less". The solution notes that some keys give (c).
- NEC model sets have no keys. Every keyed answer is our own and says so.

## Verification
Every numerical key was checked with `.venv/bin/python` in `build/parts/10/verify.py`, using numpy/sympy and complex phasors.
That covers resistor networks, nodal analysis (6 V), Millman (10 V), Thevenin (2 A), AC MPT (25 W, 10 ohm), GATE 2014 complex power (18 - j1.5),
3-phase (5.54 kW, 8 kW), pf correction (5.83 kVAR), resonance (159 Hz, BW 159 Hz, Q 50, Zdyn 100 k), transients (7.06 V, 36.8 V, 0.3 s, 2 kohm),
pole roots and Hurwitz checks, IVT/FVT, Y = Z^-1, the ABCD cascade, Z_in (symbolic) and h21. The worked examples were checked the same way.
Figures were rendered and inspected. Source polarity is drawn with `invert`, so + is at the top.

## Concerns
- One big-overfull box (38 pt) comes from a long URL in the printed bibliography (`.bbl`), not from chapter text.
  A 9 pt overfull remains in the Thevenin "other theorems" bullet.
- No macros were added and no bib entries were added.
