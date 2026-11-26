# Mock Test 1: writer report

File: `mocks/mock1.tex` (chapter 17 in the book). Generator and verification scripts: `build/parts/mock1/`
(`part1.py`, `part2.py`, `gen.py`, `verify.py`, `verify_ec.py`, `run_cpp.sh`, `cpp/q1-6.cpp`).

## Done criteria
- `python3 tools/check.py mocks/mock1.tex` -> PASS mocks/mock1.tex (100 questions)
- `tools/build_one.sh mocks/mock1.tex 17` -> OK mock1.pdf pages=18 big-overfull-boxes=0
  (the only warnings are the expected undefined `\ref{ch:...}` in the standalone build)

## Per-topic counts (from build/parts/mock1/topics.txt)

| Topic | Count | Required | OK |
|---|---|---|---|
| English: TC/SE | 2 | 2 | yes |
| English: Reading | 4 | 4 | yes |
| English: Error | 2 | 2 | yes |
| English: Analogy | 2 | 2 | yes |
| Math: Basic | 3 | 3 | yes |
| Math: Algebra | 8 | 8 | yes |
| Math: Vector | 6 | 6 | yes |
| Math: Calculus | 12 | 12 | yes |
| Math: Stats | 3 | 3 | yes |
| Math: Trig/Log | 4 | 4 | yes |
| Math: Transforms | 4 | 4 | yes |
| EC: Circuits | 5 | 5 | yes |
| EC: Electronics | 10 | 10 | yes |
| EC: CompArch | 10 | 10 | yes |
| EC: Networks | 5 | 5 | yes |
| EC: Comm | 4 | 4 | yes |
| EC: OOP | 8 | 8 | yes |
| EC: Discrete | 8 | 8 | yes |
| **Total** | 100 | 100 | yes |

## Answer-letter distribution

a=24, b=26, c=25, d=25; longest run of the same letter = 2.

## Difficulty split

Easy 35, Medium 50, Hard 15 (target 35/50/15).

## Verification
- Every math answer was checked with sympy (`verify.py`). The trig general solution (Q44) was checked by comparing the root set in [0, 2pi) of each option family (n=-12..12) with `solveset`; only the keyed family matches, and the superset family n*pi +- pi/6 is a distractor.
- Circuit, electronics, comp-arch, network, comm and discrete numbers were checked in `verify_ec.py`: CRC by mod-2 division, MST by Kruskal, symmetric relations by brute force over all 2^16 relations on 4 elements, the recurrence by iteration, the K-map minimisation by a full truth table, and cwnd by simulation.
- All 6 C++ output questions were compiled with `clang++ -std=c++17` and run (`run_cpp.sh`); the keyed outputs match the program output exactly.

## Flavour
- Standard textbook results and classic traps: (1-cos)/x^2, the king property, Euler for sin^-1 u, the resonance-case PI, adj(kA), Carson, slew rate, ripple factor, Belady, slow start, template vs non-template overload, catch without conversion.
- Passage A (engineering/infrastructure): road maintenance, build-neglect-rebuild. Passage B (science policy): metric-based research evaluation.

## Concerns
- Q8 (error spotting) is keyed "No error" (scarcely ... when is correct). This is deliberate, a hard item.
- Q55 (T-network Z-matrix): the + sign of z12 assumes standard port current directions (both into the network); this is stated implicitly.
- Q63 (DAC): it relies on the convention that full scale = (2^n - 1) steps, because the stem fixes the output for 11111111.
- Q74 lists "None" as an option; Belady's example sequence is given in the solution.
- Difficulty labels are the writer's judgement; 7 items were re-rated in `gen.py` (DIFF dict) to hit 35/50/15.
- Answers are in the option order written; no automatic shuffling. RETARGET in `gen.py` is available if the letter balance must change.
