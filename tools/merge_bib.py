#!/usr/bin/env python3
"""Rebuild sources.bib = bib/core.bib + research/*.bib + bib/*.bib (deduplicated by key).
Atomic write, so concurrent runs are safe. Non-ASCII characters are transliterated."""
import re
import os
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
files = [ROOT / "bib" / "core.bib"] + sorted((ROOT / "research").glob("*.bib")) + \
    sorted(p for p in (ROOT / "bib").glob("*.bib") if p.name != "core.bib")
seen, out = set(), []
for f in files:
    if not f.exists():
        continue
    text = f.read_text(encoding="utf-8", errors="replace")
    for m in re.finditer(r"@\w+\s*\{\s*([^,\s]+)\s*,.*?\n\}", text, re.S):
        key = m.group(1)
        if key in seen:
            continue
        seen.add(key)
        entry = unicodedata.normalize("NFKD", m.group(0)).encode("ascii", "ignore").decode()
        out.append(entry)
tmp = ROOT / f"sources.bib.tmp{os.getpid()}"
tmp.write_text("\n\n".join(out) + "\n", encoding="utf-8")
os.replace(tmp, ROOT / "sources.bib")
print(f"sources.bib: {len(out)} entries")
