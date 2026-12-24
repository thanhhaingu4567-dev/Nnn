FTEQCC ?= fteqcc64

.PHONY: assets progs progs-lq1 test

assets:
	PYTHONDONTWRITEBYTECODE=1 python3 tools/generate_assets.py

progs:
	$(FTEQCC) -src quakec -Tq1
	rm -f assets/progs/progs.lno

progs-lq1:
	$(FTEQCC) librequake-qcsrc/progs.src -D__LIBREQUAKE__ -O3
	rm -f assets/progs/progs-lq1.lno

test:
	PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
