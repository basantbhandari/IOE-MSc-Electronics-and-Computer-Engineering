#!/usr/bin/env bash
# Compile ONE chapter/mock file standalone. Usage: tools/build_one.sh chapters/03-algebra.tex
# Exit nonzero on any LaTeX error. Output: build/single/<name>/<name>.pdf
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$1"
[[ "$SRC" = /* ]] || SRC="$ROOT/$SRC"
NAME="$(basename "$SRC" .tex)"
OUT="$ROOT/build/single/$NAME"
mkdir -p "$OUT"
WRAP="$OUT/$NAME.tex"
CHNUM="${2:-}"
{
  echo '\documentclass[11pt,a4paper,twoside,openany]{book}'
  echo "\\newcommand{\\bookroot}{$ROOT}"
  echo "\\input{$ROOT/preamble.tex}"
  echo '\begin{document}'
  # make chapter numbers match the book if a number is given
  if [[ -n "$CHNUM" ]]; then echo "\\setcounter{chapter}{$((CHNUM-1))}"; fi
  echo "\\input{$SRC}"
  echo '\printbibliography[heading=subbibliography,title={Sources}]'
  echo '\end{document}'
} > "$WRAP"
cd "$OUT"
export TEXINPUTS="$ROOT//:"
export BIBINPUTS="$ROOT:"
if latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$NAME.tex" > build.log 2>&1; then
  if grep -E "^! |LaTeX Error|Undefined control sequence" "$NAME.log" >/dev/null; then
    echo "ERRORS in log:"; grep -nE -A3 "^! |LaTeX Error" "$NAME.log" | head -40; exit 1
  fi
  PAGES=$(grep -oE "Output written on .* \(([0-9]+) pages" "$NAME.log" | grep -oE "\(([0-9]+)" | tr -d '(')
  WARN=$(grep -cE "Overfull \\\\hbox \(([3-9][0-9]|[0-9]{3,})" "$NAME.log" || true)
  echo "OK $NAME.pdf  pages=$PAGES  big-overfull-boxes=$WARN  -> $OUT/$NAME.pdf"
else
  echo "BUILD FAILED for $SRC"; grep -nE -A4 "^.*:[0-9]+: |^! " "$NAME.log" | head -50; exit 1
fi
