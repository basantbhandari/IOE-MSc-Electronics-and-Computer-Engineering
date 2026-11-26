# Chapter 11 (Electronics) - blind verification

- File: `chapters/11-electronics.tex`
- Questions checked: **107** (regenerated `build/verify/11-questions.txt` with `extract11.py`)
- My blind answers: `build/verify/11-mine.txt`; diff script `build/verify/diff11.py`
- First-pass agreement with key: **107 / 107** (no key letter changed)

## Defects found and fixed

| Q | Key before | Mine | Verdict | Fix applied |
|---|---|---|---|---|
| 48 | c | c | OPTION DEFECT: (d) "current into inverting input equals current into non-inverting input" is also true for an ideal op-amp (both are 0), so two options were correct | Reworded (d) to "The inverting input draws the entire current flowing in the input resistor." (false). Key stays c. Solution updated to explain the edit |
| 74 | b | b | STEM DEFECT: "can safely carry a current of" 20 mA / 30 mA makes both correct (I_max = 31.6 mA) | Stem changed to "The maximum current a 1 kOhm, 1 W resistor can safely carry is closest to". Key stays b. Solution updated |

## Theory errors
None found. I spot-checked the formula and theory boxes: BJT/FET models, power-amp efficiencies, class B dissipation, the multistage bandwidth shrink factor, oscillator formulas, op-amp GBW/slew/offset, Schmitt/astable/IA, rectifier/Zener/LM317, converters/SCR, DAC/ADC, noise/Friis.

## Unsure, left unchanged (for parent)
- Q1 (first IC layer = p-type substrate, option d): recall question; "SiO2 layer" is a plausible alternative reading, but the substrate answer is the standard one.
- Q9 (EEPROM tunnel-oxide gap ~10 nm): textbook-specific figure, and the sources disagree on it (8-12 nm). The key (b) is the usual value.
- Q13: the key (2 mA) depends on the chapter's convention `I_D = k(V_GS - V_th)^2`, which is stated in the formula box. Under the k/2 convention the answer would be 1 mA, which is option (b). Acceptable because the convention is explicit.
- Q82 (SMPS input ripple "high"): the solution itself marks this as low confidence and no source key exists. I agree with (a).

## Checks
- `python3 tools/check.py chapters/11-electronics.tex` -> PASS (107 questions)
- `tools/build_one.sh chapters/11-electronics.tex 11` -> OK (31 pages, 0 big overfull boxes)
- Not committed.
