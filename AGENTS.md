# Agent guide

This repository publishes public pack archives and `catalog.toml`; pack sources live in
`bof3-modpacks`. Work in your own branch and worktree; never use a shared `main` or `enhanced`
checkout as a workspace.

## Rules

- Keep published pack filenames and versions stable; catalog URLs, SHA-256 digests, and byte counts
  must match the uploaded assets.
- Mods target Enhanced, not Classic. Update pack sources in `bof3-modpacks`, test with the Enhanced
  runtime, then publish here with release notes from `CHANGELOG.md`.
- Retail game fixes belong in `bof3-decomp` `main` via pull request first, then sync through
  `bof3-decomp` `enhanced` into the ports.
- Follow [CONTRIBUTING.md](CONTRIBUTING.md) for pack and engineering rules; run `make doctor` and
  `make check` (or `python3 tools/doctor.py --validate`) before opening a PR.
- Never commit game data, retail assets, local paths, or generated build output.

## Current architecture and breadcrumbs

- **Unified catalog schema:** `catalog.toml` declares both `schema = 1` and `version = 1` so new
  readers and existing v0.6.4 clients share the same catalog. Each `[[packs]]` entry carries
  `version`, `category`, `schema = 1`, HTTPS release `url`, lowercase 64-hex `sha256`, and `bytes`.
- **Retired packs:** `themes` (`themes.pk4`) and `haptic-feedback` (`haptic-feedback.pk4`) are
  retired and rejected by `tools/doctor.py`. Custom user theme packs remain supported locally by
  Enhanced; controller haptics are handled natively by Enhanced.
- **Optional 60fps opening movie packs:** Never commit video binaries or placeholder URLs into live
  `[[packs]]`. Use `opening_pack.py` from `bof3-modpacks` to compute the SHA-256 and emit the
  `category = "movie"`, `restart_required = true` entry (256 MiB limit).
- **Public cross-project links:** Pack sources live in
  [bof3-modpacks](https://github.com/raulcorreia7/bof3-modpacks), the runtime loader lives in
  [bof3-enhanced](https://github.com/raulcorreia7/bof3-enhanced), and retail fixes go through
  [bof3-decomp](https://github.com/raulcorreia7/bof3-decomp).
- **Limitations:** Removing `themes.pk4` hides it from live v0.6.4 Browse Mods clients as soon as
  `main` updates; coordinate merges accordingly.
