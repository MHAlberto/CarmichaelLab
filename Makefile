# CarmichaelLab Makefile (POSIX / Git Bash / WSL; on Windows PowerShell use .\scripts\lab.ps1)

UV ?= $(HOME)/.local/bin/uv
CARGO ?= $(HOME)/.cargo/bin/cargo
LAKE ?= $(HOME)/.elan/bin/lake

.PHONY: doctor test-python test-rust bench-rust build-lean test-pari build-paper search verify-all

doctor:
	bash environment/doctor.sh

test-python:
	cd python && $(UV) run pytest -v

test-rust:
	cd rust && $(CARGO) test && $(CARGO) build --release

bench-rust:
	cd rust && $(CARGO) bench

build-lean:
	cd lean && $(LAKE) build

test-pari:
	./environment/tools/pari/gp64.exe -q -f pari/examples.gp

build-paper:
	cd paper && pdflatex -interaction=nonstopmode main.tex && bibtex main && pdflatex -interaction=nonstopmode main.tex && pdflatex -interaction=nonstopmode main.tex

search:
	cd python && $(UV) run clab-search "$(Q)" --scope all --max-hits 10

verify-all: test-python test-rust build-lean test-pari build-paper
	@echo "All CarmichaelLab verification checks passed."
