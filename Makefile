# Makefile to assist in building site content
#
# in_file  ?= cv.md

# ~/.local/bin is where the pinned pandoc from scripts/install-pandoc.sh lands.
export PATH := $(PATH):/opt/buildhome/.local/bin:$(HOME)/.local/bin

# uv runs inji from the locked project environment (pyproject.toml, uv.lock).
# Use uv when it is installed. Otherwise pip, which every Python image has,
# fetches it, and `python3 -m uv` runs it without needing its script on PATH.
UV := $(shell command -v uv 2>/dev/null || echo python3 -m uv)
INJI := $(UV) run --locked inji
PY := $(UV) run --locked python3

# Cloudflare Pages publishes this directory, so the environment must live outside it.
export UV_PROJECT_ENVIRONMENT ?= $(or $(TMPDIR),/tmp)/shalomb-venv

.DEFAULT_GOAL := html

.PHONY: deps
deps:
	@command -v uv >/dev/null 2>&1 || python3 -m pip install --quiet uv
	$(UV) --version
	$(INJI) --version

.PHONY: html html-tidy
html:
	$(INJI) _layouts/base.html.j2 > index.html
	$(INJI) _layouts/now.html.j2 > now/index.html
	rm -vfr cv/shalom_bhooshi-cv.pdf .git/
	find ./ -ls

# Install pinned Typst static binary (~1s) only when missing (Cloudflare Pages / CI).
.PHONY: typst
typst:
	@command -v typst >/dev/null 2>&1 || sh scripts/install-typst.sh
	@typst --version

# Legacy pandoc bootstrap (kept for local docx/odt/rtf exports via `cd cv && make all`).
.PHONY: pandoc
pandoc:
	@command -v pandoc >/dev/null 2>&1 || sh scripts/install-pandoc.sh
	@pandoc --version | head -1

.PHONY: cv
cv: typst
	$(PY) cv/toolkit/cvbuild.py html
	BUILD_SHA=$$(git rev-parse --short HEAD 2>/dev/null || echo dev); \
	typst compile --root cv cv/templates/cv.typ cv/cv.pdf --input view=views/public-cv.yaml --input build_id="$$BUILD_SHA"
	$(PY) cv/toolkit/cvbuild.py checksums
	$(PY) cv/toolkit/cvbuild.py check
	ls -l cv/cv.html cv/index.html cv/cv.pdf cv/SHA256SUMS

.PHONY: build
build: deps cv html

tidy: html
	@ tidy -qi -utf8 --show-warnings yes < index.html > index.html.tidy
	@ mv index.html.tidy index.html

.PHONY: watch
watch:
	env=dev make html
	env=dev watchmedo shell-command --patterns="*.j2;*.md;*.css" --recursive \
		--command="cd $$PWD && make html"

.PHONY: serve
serve: html
	@ cd $$(git rev-parse --show-toplevel) && \
		python -m http.server 8000 --bind 0.0.0.0
