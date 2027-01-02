# Breath of Fire III Enhanced mod packs: validation, linting, formatting, and release helpers.
PYTHON ?= $(or $(shell command -v python3 2>/dev/null),$(shell command -v python 2>/dev/null),python3)
MD_SOURCES = AGENTS.md README.md CONTRIBUTING.md CHANGELOG.md SECURITY.md
PY_SOURCES = tools tests
MDFORMAT ?= $(if $(shell command -v mdformat 2>/dev/null),mdformat,uvx --quiet --with mdformat-gfm==0.4.1 mdformat@0.7.21)
RUFF ?= $(if $(shell command -v ruff 2>/dev/null),ruff,uvx --quiet ruff@0.17.8)
GIT_CLIFF ?= $(if $(shell command -v git-cliff 2>/dev/null),git-cliff,uvx --quiet git-cliff@2.10.1)
KACL ?= $(if $(shell command -v kacl-cli 2>/dev/null),kacl-cli,uvx --quiet --from python-kacl==0.6.7 kacl-cli)

.DEFAULT_GOAL := help
.PHONY: help doctor validate lint test format format-check changelog release-check release-notes check

##@ Start
help: ## Show this list.
	@echo "bof3-mods: public mod pack release catalog and maintainer checks"
	@awk 'BEGIN{FS=":.*## "} /^##@/{printf "\n%s\n", substr($$0,5)} /^[a-z0-9-]+:.*## /{printf "  %-17s %s\n", $$1, $$2}' $(MAKEFILE_LIST)
	@echo
	@echo "Variables: PYTHON=$(PYTHON), CHECK=1 (format: verify only), SINCE=<ref> (changelog), VERSION=X.Y.Z (release-notes)."

##@ Check
doctor: ## Check Python, optional tools, required files, and catalog validity.
	@"$(PYTHON)" tools/doctor.py --doctor

validate: ## Validate catalog.toml schema, URLs, SHA-256 digests, and README table.
	@"$(PYTHON)" tools/doctor.py --validate

lint: ## Run ruff lint and format checks on Python tools and tests.
	$(RUFF) check $(PY_SOURCES)
	$(RUFF) format --check $(PY_SOURCES)

test: validate ## Validate catalog and run tools/doctor.py unit tests.
	@"$(PYTHON)" -m unittest discover -s tests -v

format-check: ## Verify Markdown formatting.
	$(MAKE) format CHECK=1

format: ## Format Markdown; CHECK=1 only verifies.
ifeq ($(CHECK),1)
	$(MDFORMAT) --check --wrap 100 $(MD_SOURCES)
else
	$(MDFORMAT) --wrap 100 $(MD_SOURCES)
endif

check: ## Run doctor, validate, lint, unit tests, and changelog verification.
	$(MAKE) doctor
	$(MAKE) validate
	$(MAKE) lint
	$(MAKE) test
	$(MAKE) release-check

##@ Release
changelog: ## Preview changelog entries from git history (optional SINCE=<ref>).
	$(GIT_CLIFF) $(if $(SINCE),$(SINCE)..HEAD,--unreleased)

release-check: ## Verify CHANGELOG.md structure via kacl-cli.
	$(KACL) verify

release-notes: ## Print release notes for VERSION (default unreleased).
	@v="$${VERSION:-unreleased}"; $(KACL) get "$$v" | tail -n +2
