.PHONY: assets test

assets:
	PYTHONDONTWRITEBYTECODE=1 python3 tools/generate_assets.py

test:
	PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
