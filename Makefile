LATEXMK ?= $(shell command -v latexmk 2>/dev/null || echo /Library/TeX/texbin/latexmk)

.PHONY: build
build:
	rm -rf build
	$(LATEXMK) -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build main.tex
	@grep -o "Output written on .*" build/main.log
