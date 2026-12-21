# SPDX-License-Identifier: MIT
export SOURCE_DATE_EPOCH := 1797897600
export FORCE_SOURCE_DATE := 1
export TZ := UTC
PYTHON ?= python3
LATEX := pdflatex -interaction=nonstopmode -halt-on-error -file-line-error -no-shell-escape
.PHONY: all pdf build check verify clean
all: pdf
pdf: build
	cp build/main.pdf paper/main.pdf
build:
	mkdir -p build
	cp paper/main.tex build/main.tex
	cd build && for pass in 1 2 3 ; do \
		$(LATEX) main.tex > run.log || { tail -60 run.log ; exit 1 ; } ; \
	done
	@if grep -E 'Overfull|Underfull|undefined|multiply defined|Missing character|Rerun to get|Warning:' build/main.log ; then exit 1 ; fi
	@grep 'Output written' build/main.log
verify:
	mkdir -p build
	$(PYTHON) -B scripts/check.py > build/results.txt
	diff -u results.txt build/results.txt
	cat build/results.txt
check: verify build
	cmp build/main.pdf paper/main.pdf
clean:
	rm -f build/main.aux build/main.log build/main.out build/main.pdf build/main.tex build/run.log build/results.txt
