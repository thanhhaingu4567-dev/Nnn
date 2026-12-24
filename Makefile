FTEQCC ?= fteqcc64

.PHONY: assets progs test

assets:
	PYTHONDONTWRITEBYTECODE=1 python3 tools/generate_assets.py

progs:
	$(FTEQCC) -src quakec -Tq1

test:
	PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
