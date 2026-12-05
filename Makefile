PYTHON ?= python3

.PHONY: bootstrap check sync

bootstrap:
	mkdir -p local secrets certs data charts captures logs backups tmp

check:
	$(PYTHON) scripts/check.py
	$(PYTHON) scripts/test-nav-exchange.py
	$(PYTHON) scripts/test-browser-vnc-bridge.py
	bash -n scripts/commit-ai.sh scripts/sync.sh deployment/desktop/start-fast-web.sh

sync:
	bash scripts/sync.sh
