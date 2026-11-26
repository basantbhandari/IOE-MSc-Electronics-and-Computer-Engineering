# Chapter 15 writer report: Object Oriented Programming in C++

File: `chapters/15-oop-cpp.tex` (resumed job; the theory from the earlier session was kept as is).

## Final checks
```
PASS chapters/15-oop-cpp.tex  (88 questions)
OK 15-oop-cpp.pdf  pages=31  big-overfull-boxes=2
```
The 2 overfull boxes left are long GeeksforGeeks URLs in the shared bibliography, not in the chapter body. I fixed two theory overfulls with small wording edits: the virtual-call-in-constructor bullet, and the `nocreate`/`noreplace` row of the open-modes table.

## Question counts (88 total, target 60)
| Tag | Count |
|---|---|
| `\tagext{GATE CS 2005}` | 1 |
| `\tagext{NEC Licence}` (ACtE official model 2025) | 9 |
| `\tagext{NEC Licence 2080 (recall)}` | 5 |
| `\tagext{PSC}` | 5 |
| `\tagext{NEC prep set}` (Studocu C++ MCQ compilation) | 4 |
| `\tagext{GfG}` (C++ quizzes) | 19 |
| `\tagpractice` | 45 |

- Answer letters: a 23, b 21, c 23, d 21. No run of the same letter is longer than 2.
- Difficulty: about 30% recall, about 50% one- or two-step traces, about 20% hard. The hard ones include Q16, 26, 35, 52, 64, 66, 74, 76, 83 and 84.

## Subtopics (in question order)
OOP concepts (1-7), C++ intro and constructors (8-18), encapsulation/static/friend/const (19-29), operator overloading and conversions (30-40), inheritance including visibility, hiding, ctor/dtor order and virtual base (41-53), polymorphism/virtual/abstract/slicing/default args/vtable (54-69), templates (70-77), file handling and exceptions (78-88).

## Verification
Every code stem (48 in all) was extracted from the final `.tex`, compiled with `clang++ -std=c++17` and run. The output was compared with the keyed option, and all of them match. The script is `~/.hermes/cache/scratch/oop15/verify.py` and the snippets are in the same folder.

## Research items edited or omitted
- **OOP-10** (NEC 2080 templates/macros "which is incorrect"): **omitted**. The wording is broken and the key is disputed between two transcriptions (tapendrapandey says "all correct"; PANA says "b and c"), so no defensible single answer exists.
- **OOP-25** (default class visibility): **omitted** as a duplicate of OOP-13 (Q20).
- **OOP-26** (copy-constructor syntax, Q9): option (a) `ClassName(ClassName&)` was also legal, so I replaced it with a pointer version. The solution says so.
- **OOP-7** (virtual syntax, Q56): option (b) `void virtual func();` also compiles, so I replaced it. The solution says so.
- **OOP-17** (PSC, Q58): the OCR stem was truncated. I rebuilt it so that the order of the blanks matters, because options A and D held the same pair of words.
- **OOP-43** (template `max`, Q72): with `using namespace std;`, clang reports all three calls as errors because of the clash with `std::max`. The stem now uses `std::` qualification, so the source key (error only in the last line) is exact. The solution notes this.
- **OOP-39 and OOP-36**: had five options. I folded or dropped one without changing the key.
- **OOP-30, 31, 34, 35, 38 and 41**: the sources gave three options or none, so I added distractors.
- Options in several GfG/PSC items were reordered to balance the answer letters. Their content is unchanged.

## Concerns
- Q85 depends on `sizeof(Rec) == 12` (4-byte int, no extra padding). The stem states the 4-byte int and the printed size is one of the outputs, so the item stays consistent.
- Q54 (NEC 2080 item) deletes through a base pointer whose destructor is not virtual. The printed output is still B, and the solution mentions the UB.
