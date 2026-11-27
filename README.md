# IOE-MSc-Electronics-and-Computer-Engineering

Build the book (MacTeX: XeLaTeX + latexmk + bibtex):

    make            # -> build/main.pdf
    make force      # full rebuild
    make view       # open the PDF
    make clean      # remove aux files
    make distclean  # remove all build output

Python QA tools (optional, not needed for the PDF) are managed with uv:

    uv sync                          # create/update .venv from uv.lock
    uv run tools/check.py chapters/*.tex mocks/*.tex
    uv add <pkg> / uv lock --upgrade # add or upgrade dependencies
