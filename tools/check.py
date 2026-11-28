#!/usr/bin/env python3
"""Structural checker for chapter/mock .tex files.

Usage: python3 tools/check.py FILE.tex [FILE.tex ...]
Exit 0 only if every file passes:
  - chapters: every question (\\mcq{, \\mcqlong{, \\begin{mcqx}) is followed by \\qans{letter}{solution}
  - mocks: #questions == #\\ans == #\\sol, numbered 1..N in order
  - every answer letter is a, b, c or d
  - every mcqx block has exactly one \\options
"""
import re
import sys
from pathlib import Path


def strip_comments(text: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*", "", line) for line in text.splitlines())


def check(path: Path) -> tuple:
    errs = []
    t = strip_comments(path.read_text(encoding="utf-8"))
    nq = len(re.findall(r"\\mcq(?:long)?\s*\{", t)) + len(re.findall(r"\\begin\{mcqx\}", t))
    if nq == 0:
        errs.append("no questions found")
    if "\\qans{" in t:
        errs += check_inline(t, nq)
    else:
        errs += check_end_key(t, nq)
    for m in re.finditer(r"\\begin\{mcqx\}(.*?)\\end\{mcqx\}", t, re.S):
        if len(re.findall(r"\\options\s*\{", m.group(1))) != 1:
            errs.append("an mcqx block lacks exactly one \\options")
    return nq, errs


def check_inline(t: str, nq: int) -> list:
    """Chapters: every question is followed by \\qans{letter}{solution} before the next question."""
    errs = []
    events = sorted(
        [(m.start(), "Q") for m in re.finditer(r"\\mcq(?:long)?\s*\{|\\begin\{mcqx\}", t)]
        + [(m.start(), m.group(1).strip()) for m in re.finditer(r"\\qans\{([^}]*)\}", t)]
    )
    seq = [e for _, e in events]
    na = len(seq) - seq.count("Q")
    if na != nq:
        errs.append(f"count mismatch: questions={nq} answers={na}")
    for i, e in enumerate(seq):
        if e == "Q" and (i + 1 == len(seq) or seq[i + 1] == "Q"):
            errs.append(f"question {seq[:i + 1].count('Q')} has no \\qans after it")
        elif e != "Q" and e not in {"a", "b", "c", "d"}:
            errs.append(f"answer after question {seq[:i].count('Q')} has invalid letter '{e}'")
    return errs


def check_end_key(t: str, nq: int) -> list:
    """Mocks: \\ans{n}{letter} and \\sol{n}{...} numbered 1..N at the end."""
    errs = []
    ans = re.findall(r"\\ans\{\s*(\d+)\s*\}\{\s*([^}]*)\s*\}", t)
    sols = re.findall(r"\\sol\{\s*(\d+)\s*\}", t)
    if not (nq == len(ans) == len(sols)):
        errs.append(f"count mismatch: questions={nq} answers={len(ans)} solutions={len(sols)}")
    for name, nums in (("answer", [int(n) for n, _ in ans]), ("solution", [int(n) for n in sols])):
        if nums != list(range(1, len(nums) + 1)):
            bad = next((i for i, n in enumerate(nums, 1) if n != i), len(nums))
            errs.append(f"{name} numbering not 1..N (first bad near position {bad})")
    for n, a in ans:
        if a.strip() not in {"a", "b", "c", "d"}:
            errs.append(f"answer {n} has invalid letter '{a}'")
    return errs


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    bad = 0
    for f in argv[1:]:
        nq, errs = check(Path(f))
        if errs:
            bad += 1
            print(f"FAIL {f}")
            for e in errs:
                print(f"   - {e}")
        else:
            print(f"PASS {f}  ({nq} questions)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
