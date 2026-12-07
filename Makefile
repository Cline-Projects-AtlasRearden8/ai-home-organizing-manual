.PHONY: all clean html help

all: html

html: docs/cleaning-schedules.html docs/decluttering.html docs/inventory.html

docs/%.html: docs/%.md
	python3 build_html.py
	@echo "Built $@ from $<"

clean:
	rm -f docs/*.html

help:
	@echo "Available targets:"
	@echo "  make html     - Build static HTML from Markdown docs"
	@echo "  make clean    - Remove generated HTML files"
	@echo "  make all      - Build all HTML files (default)"