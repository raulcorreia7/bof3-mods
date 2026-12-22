<!-- Title: a conventional subject, such as `fix: ...` or `docs: ...`. -->

## What

<!-- One or two sentences in the present tense: what changes. -->

## Why

<!-- One sentence: why the change is needed. -->

## Usage and examples

<!-- Concrete `catalog.toml` entries, pack install steps, or commands. Write N/A if internal-only. -->

## Visual proof

<!-- Before/after screenshots, GIFs, or short clips for visual or pack-preview changes. Write N/A otherwise. -->

## Verification and numbers

<!-- Exact commands run and empirical metrics (pack count, SHA-256 checksums, byte counts). -->

## Checks

- [ ] `make doctor` and `make validate` pass.
- [ ] `make check` and `make release-check` pass.
- [ ] No private paths, game data, or video binaries are committed.
- [ ] `CHANGELOG.md` and `README.md` are updated when catalog entries change.
