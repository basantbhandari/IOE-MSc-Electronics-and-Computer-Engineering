# Chapter 12 (Computer Architecture & Digital Logic) - blind verification

- File: `chapters/12-comp-arch.tex`
- N checked: **188** (questions file `build/verify/12-questions.txt`, my answers `build/verify/12-mine.txt`)
- First-pass agreement with the key: **187 / 188** (1 key mismatch). After fixes: 188/188.
- Computable items (2's complement, base conversion, IEEE-754, cache tag/index, AMAT/EAT,
  pipeline, DMA blocking, ADC/DAC, page-replacement, CPU scheduling, SSTF) re-solved by hand
  and spot-checked with a script (`~/.hermes/cache/scratch/verify-12/diff.py`).

## Mismatches / defects

| Q | Key before | Mine | Verdict | Fix applied |
|---|---|---|---|---|
| 132 | b | c | KEY WRONG (GATE CS 2005: single INTR/INTA line, daisy-chained grant; accepted answer (C), confirmed on GATE Overflow / electrical4u; research file had B) | `\ans{132}{c}`; solution rewritten |
| 137 | d | d | STEM/OPTION DEFECT: option (c) "Interrupt mode" is also not a DMA mode, so two options were correct | option (c) changed to "Transparent mode"; solution notes the change |
| 142 | d (256) | d | STEM/OPTION DEFECT: option (b) 512 is defensible (256 in + 256 out, Gaonkar-style count) | option (b) changed to 128; solution notes the change |
| 179 | b | b | STEM DEFECT: "an assembler ... for another machine" is a cross-assembler, not a cross-compiler | stem changed to "A compiler that runs on one machine ..."; solution rewritten |
| 45 | d | d | Solution mislabels distractors ((b)/(c)/(d) instead of (a)/(b)/(c)) | solution letters corrected |
| 47 | d | d | Solution says "(b) lists the same indices"; it is (a) | corrected |
| 52 | b | b | Solution says "swapping them gives (b)" (the key); swapped answer is (a) | corrected |
| 67 | c | c | Solution says the full-adder parts are option (c)'s; they are option (b)'s | corrected |

## Theory errors fixed
- I/O section (Interrupt-driven bullet): "A single INTR/INTA pair supports many devices but not
  vectoring" contradicted the correct Q132 answer. Now says that daisy chaining gives both
  multiple devices and vectoring (the granted device puts its vector/RST code on the data bus).

## Unsure, left unchanged (for the parent)
- Q94 (8-bit ADC, 0-10.24 V, max quantisation error): keyed 20 mV (+-1/2 LSB, as the theory box
  says). 40 mV (1 LSB, truncating quantiser) is also an option; standard convention supports 20 mV.
- Q105 (GATE 2008 inclusion): keyed (a) "4 only", matching the official GATE key; some
  solutions argue L1 write-through is also needed, but option (b) here is "1 and 2 only", so it
  does not compete.
- Q1 (microprocessor "bandwidth" = bits per instruction) and Q56 (4:16 decoder = binary to
  hex): textbook-MCQ conventions with weak definitions; keys follow the common convention.
- Q128: chapter keys (b) against the research-source key (d); I agree with (b) (renaming does
  remove all register WAR hazards), which matches the GATE Overflow consensus.

## Build
- `python3 tools/check.py chapters/12-comp-arch.tex` -> PASS (188 questions)
- `tools/build_one.sh chapters/12-comp-arch.tex 12` -> OK, pages=39, big-overfull-boxes=0
