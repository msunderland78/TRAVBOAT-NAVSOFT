PYTHON ?= python3

.PHONY: bootstrap check sync

bootstrap:
	mkdir -p local secrets certs data charts captures logs backups tmp

check:
	$(PYTHON) scripts/check.py
	bash -n scripts/commit-ai.sh scripts/sync.sh

sync:
	bash scripts/sync.sh
