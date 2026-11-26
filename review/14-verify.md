# Chapter 14 (Communication System) — blind verification

- File: chapters/14-communication.tex
- Questions checked: 96 (solved blind from build/verify/14-questions.txt; answers in build/verify/14-mine.txt)
- Agreement with key on first pass: **96 / 96**
- Numerical items re-computed with build/verify/num14.py (Q9, 23, 28, 39, 44, 51, 52, 62, 78, 83, 86, 91, 94) — all match the keyed options.

## Mismatches / defects

| Q | Key before | Mine | Verdict | Fix applied |
|---|---|---|---|---|
| 23 | a | a | Key correct; solution mis-explains distractor (d) ("drops the factor m" would give 27.6 us, not 110 us) | Sol now says (d) uses m^2 instead of m; (b) is 1/omega_m |
| 11 | a | a | Solution typo: unclosed `` quote | Added closing '' |
| 72 | d | d | Solution typo: unclosed `` quote | Added closing '' |
| 82 | d | d | Solution typo: unclosed `` quote | Added closing '' |

No key letters changed. No stems/options changed.

## Theory boxes
Read all theory/formula/tip/trap boxes and figures (AMI and Manchester waveforms, QPSK Gray map checked bit by bit). No factual errors found.

## Left unchanged (for parent's judgment)
- Q25 (FM in the microwave band), Q68 (BPSK minimum BW = 10 MHz vs null-to-null 20 MHz), Q70 (OOK vs FSK for telegraphy): convention-dependent source items with no official key. The chapter's choices are defensible and the solutions explain the alternative. I agree with all three.
- Theory line ~181 / Sol 24: "FM SNR gain over AM about 3beta^2". Textbooks quote this figure differently (3beta^2 in Kennedy-style texts, 1.5beta^2 vs baseband, 4.5beta^2 vs AM at m=1). Not tested by any question's key.
- Q35: at f_IF = 5 MHz the image of 58 MHz lands exactly on 68 MHz (band edge). This is the standard GATE answer; left as is.

## Checks
- `python3 tools/check.py chapters/14-communication.tex`: PASS (96 questions)
- `tools/build_one.sh chapters/14-communication.tex 14`: OK (24 pages, 0 big overfull boxes)
