TEXBIN  ?= /Library/TeX/texbin
LATEXMK := $(TEXBIN)/latexmk
OUTDIR  := build
MAIN    := main
LMFLAGS := -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -outdir=$(OUTDIR)

SOURCES := $(MAIN).tex preamble.tex \
           $(wildcard chapters/*.tex mocks/*.tex appendix/*.tex)

.PHONY: all book force view clean distclean

all: book

book: $(OUTDIR)/$(MAIN).pdf

$(OUTDIR)/$(MAIN).pdf: $(SOURCES)
	@mkdir -p $(OUTDIR)
	$(LATEXMK) $(LMFLAGS) $(MAIN).tex
	@grep -o "Output written on .*" $(OUTDIR)/$(MAIN).log || true

force:
	@mkdir -p $(OUTDIR)
	$(LATEXMK) -g $(LMFLAGS) $(MAIN).tex
	@grep -o "Output written on .*" $(OUTDIR)/$(MAIN).log || true

view: book
	open $(OUTDIR)/$(MAIN).pdf

clean:
	$(LATEXMK) -c -outdir=$(OUTDIR) $(MAIN).tex

distclean:
	$(LATEXMK) -C -outdir=$(OUTDIR) $(MAIN).tex
	$(LATEXMK) -C $(MAIN).tex
