# Chapter 14 (Communication System): writer report

File: `chapters/14-communication.tex` (generated from `build/parts/14/theory.tex` + `build/parts/14/qbank.py`
by `build/parts/14/assemble.py`; run `cd build/parts/14 && ../../../.venv/bin/python assemble.py`).

## Final check lines
```
PASS chapters/14-communication.tex  (96 questions)
OK 14-communication.pdf  pages=24  big-overfull-boxes=1
```
Target was 40, and there are 96 questions. The one big overfull box (37.9 pt) is in the bibliography: the long
nec.gov.np URL of `ec1_nec_aexe2025`. It comes from the shared bib, not the chapter body. The chapter body has no overfull boxes above 0.3 pt.

## Question counts by tag
- External, NEC Licence models: AExE 2025 (`ec1_nec_aexe2025`) 12, AEEE (`ec1_utc_aeee`) 9, ECIE (`ec1_scribd_ecie`) 7
- External, NEC Licence 2080 recall (`ec1_scribd_bct2080`) 1; NTC Level-7 model (`ec1_engghall_ntcmodel`) 1
- External, GATE EC: 11 in total. That is 9 from `ec1_goec` and 2 (2016) from `ec1_examside_analogcomm`. The 4 NAT items are converted to MCQs.
- Practice (original): 55
- Past/Model: 0
- Answer letters: a 23, b 24, c 26, d 23. The longest run is 3.

## Subtopics (sections)
Basics, signals, propagation and transmission lines; AM (DSB-FC/SC, SSB, VSB, envelope detector); FM/PM (Carson,
Bessel, multipliers, pre-emphasis); superheterodyne and image frequency; noise (thermal, NF, Friis); sampling, PCM,
SQNR, companding, DM, TDM/T1/E1/ISDN; line codes (with waveform figure); digital modulation (bandwidth, raised cosine,
BER ranking, constellations); information theory, Shannon capacity, coding; spread spectrum, multiple access and wireless facts.

## Research coverage
I included all 41 Communication items (77 to 116, plus 85b) and omitted none. The NEC items have no source key, so their solutions say "our answer".
- Item 78 (AM index, "peak-to-peak 2 V"): this is strictly 0.1, which is not an option. I changed the stem to "peak amplitude 2 V" (key a) and noted the change in the solution.
- Item 96 (8-level PAM "each level representing 2 bits"): I dropped the inconsistent phrase. The key is 60 Mbps, and the solution notes the change.
- Item 77 (BPSK minimum bandwidth): I used the Nyquist convention (10 MHz). The solution notes the 20 MHz null-to-null alternative.
- Items 89 (microwave = FM) and 91 (telegraphy = OOK) are ambiguous. I chose the textbook answer and explained it.
- I reordered the options of some NEC items to balance the answer letters. The solutions say "Options reordered from the source".

## Verification
I checked every numerical answer with `.venv/bin/python` (scipy for J0 and erfc). The checks covered processing gains of 24 dB and 21.1 dB, GATE 2000 (Delta f 1485 kHz, giving B of about 2.98 MHz),
GATE 2002 (100 pi rad, 7.5 kHz), GATE 2009 (Delta = 0.0668 V), 48 dB SQNR, image rejection 42.8 dB, kTB = -114 dBm, Vn = 0.40 uV,
Te = 288.6 K, Friis 2.1, DM 0.637 V, n = 7 bits, 64-QAM 6 MHz, BPSK BER 9.7e-6, Shannon 29.9 kbps, H(0.1) = 0.469, 4.77 dB,
the diagonal-clipping RC of 55.1 us, LOS 57.7 km, AM powers and currents, and the theory worked examples.
I also printed a final stem-to-correct-option table and reviewed it.

## Concerns
- Bandwidth conventions (Nyquist vs null-to-null) differ between textbooks. The theory states both.
