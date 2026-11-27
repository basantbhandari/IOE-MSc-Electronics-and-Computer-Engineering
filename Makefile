TEXBIN  ?= /Library/TeX/texbin
LATEXMK := $(TEXBIN)/latexmk
OUTDIR  := build
MAIN    := main
LMFLAGS := -xelatex -usepretex='\def\bookroot{$(CURDIR)}' -interaction=nonstopmode -halt-on-error -file-line-error -outdir=$(OUTDIR)

SOURCES := $(MAIN).tex preamble.tex sources.bib \
           $(wildcard frontmatter/*.tex chapters/*.tex mocks/*.tex appendix/*.tex)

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
	rm -f $(MAIN)-blx.bib $(MAIN).run.xml $(MAIN).bbl
