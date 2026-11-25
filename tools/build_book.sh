#!/usr/bin/env bash
# Build the full book: build/main.pdf
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
python3 tools/check.py chapters/[0-9]*.tex mocks/*.tex 2>/dev/null | grep -v '^PASS' || true
latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build main.tex > build/main-build.log 2>&1 || {
  echo "BUILD FAILED"; grep -nE -A4 "^.*:[0-9]+: |^! " build/main.log | head -60; exit 1; }
PAGES=$(grep -oE "Output written on .* \(([0-9]+) pages" build/main.log | grep -oE "\(([0-9]+)" | tr -d '(')
echo "OK build/main.pdf pages=$PAGES"
