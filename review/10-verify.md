# Chapter 10 (Electrical Circuit and System) - blind verification

- File: chapters/10-circuits.tex
- N checked: 92 (check.py: PASS, 92 questions)
- First-pass agreement: 92/92. My blind answers are in build/verify/10-mine.txt. I diffed them against the \ans key with a script (~/.hermes/cache/scratch/verify-10/diff.py).
- Key letter distribution: a 20, b 26, c 27, d 19.

## Mismatches / defects

| Q | Key before | My answer | Verdict | Fix applied |
|---|-----------|-----------|---------|-------------|
| - | - | - | No mismatches | none |

## Figure checks
I rendered the circuits for Q11, Q22 and Q62 standalone with the same circuitikz `american` option and looked at them:
- With `invert`, every voltage source has + at the top.
- The Q11 current source arrow points down, so it draws current out of the top node. This matches the stem wording and the solution: V = 6 V.
- The Q22 figure gives a 2 A load current (Vth = 18 V, Rth = 3 ohm).
- The Q62 figure gives di/dt = 5 A/s.
- Q84 (T-network): z11 = 9 ohm, z12 = 6 ohm. The circuit was read from source.

## Solutions / theory
- I checked every \sol for agreement with its key and for correct distractor explanations (e.g. Q41 no-conjugate gives (b), Q23 using |Z| gives 20 W, Q11 opposite current direction gives 14 V). No contradictions.
- I checked the theory boxes and worked examples numerically: waveform FF/CF table, parallel RL angle, 3-phase relations and the two-wattmeter example, coil PF-correction example, practical tank example, RL switching example, Hurwitz K-range, T-network z/y/ABCD and Z_in example, and two-port conversion formulas. No factual errors found.
- Theory errors fixed: none.

## Unsure / left unchanged (for parent)
- Q17 (ECIE model, "ratio of power delivered to source power at max power transfer through a network"): key (b) "may be 0.5 or less". The solution already notes that some keys give (c). For a single source driving a passive network, the ratio is at most 0.5, and my analysis agrees with (b). Left as is.
- Q44: "equivalent delta (same phase impedances, same supply)" gives 3P (c). The bracket removes the ambiguity, and the solution explains the alternative reading. Left as is.

## Results
- No edits to chapters/10-circuits.tex.
- check.py: PASS (92).
- build_one.sh chapters/10-circuits.tex 10: OK (23 pages, 0 big overfull boxes).
