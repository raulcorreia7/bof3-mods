# Breath of Fire III Enhanced mod packs: validation, formatting, and release helpers.
PYTHON ?= $(or $(shell command -v python3 2>/dev/null),$(shell command -v python 2>/dev/null),python3)
MD_SOURCES = AGENTS.md README.md CONTRIBUTING.md CHANGELOG.md
MDFORMAT ?= $(if $(shell command -v mdformat 2>/dev/null),mdformat,uvx --quiet --with mdformat-gfm==0.4.1 mdformat@0.7.21)
GIT_CLIFF ?= $(if $(shell command -v git-cliff 2>/dev/null),git-cliff,uvx --quiet git-cliff@2.10.1)
KACL ?= $(if $(shell command -v kacl-cli 2>/dev/null),kacl-cli,uvx --quiet --from python-kacl==0.6.7 kacl-cli)

.DEFAULT_GOAL := help
.PHONY: help doctor validate test format format-check changelog release-check release-notes check

##@ Start
help: ## Show this list.
	@echo "bof3-mods: public PK4 release catalog and maintainer checks"
	@awk 'BEGIN{FS=":.*## "} /^##@/{printf "\n%s\n", substr($$0,5)} /^[a-z0-9-]+:.*## /{printf "  %-17s %s\n", $$1, $$2}' $(MAKEFILE_LIST)
	@echo
	@echo "Variables: PYTHON=$(PYTHON), CHECK=1 (format: verify only), SINCE=<ref> (changelog), VERSION=X.Y.Z (release-notes)."

##@ Check
doctor: ## Check Python, optional tools, required files, and catalog validity.
	@"$(PYTHON)" tools/doctor.py --doctor

validate: ## Validate catalog.toml schema, URLs, SHA-256 digests, and README table.
	@"$(PYTHON)" tools/doctor.py --validate

test: validate ## Alias for validate.

format-check: ## Verify Markdown formatting.
	$(MAKE) format CHECK=1

format: ## Format Markdown; CHECK=1 only verifies.
ifeq ($(CHECK),1)
	$(MDFORMAT) --check --wrap 100 $(MD_SOURCES)
else
	$(MDFORMAT) --wrap 100 $(MD_SOURCES)
endif

check: ## Run doctor and catalog validation (note: release-check runs strict kacl-cli verify).
	$(MAKE) doctor
	$(MAKE) validate

##@ Release
changelog: ## Preview changelog entries from git history (optional SINCE=<ref>).
	$(GIT_CLIFF) $(if $(SINCE),$(SINCE)..HEAD,--unreleased)

release-check: ## Verify CHANGELOG.md structure via kacl-cli.
	$(KACL) verify

release-notes: ## Print release notes for VERSION (default unreleased).
	@v="$${VERSION:-unreleased}"; $(KACL) get "$$v" | tail -n +2
