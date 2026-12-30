# Agent guide

This repository publishes public pack archives and `catalog.toml`; pack sources live in
[bof3-modpacks](https://github.com/raulcorreia7/bof3-modpacks). Work in a topic branch and worktree
outside `/tmp` (never edit a shared `main` or `enhanced` checkout, never put worktrees or build
directories under `/tmp`, and set `core.fsmonitor=false` per worktree).

## Rules

- Keep published pack filenames and versions stable; catalog URLs, SHA-256 digests, and byte counts
  must match the uploaded assets.
- Mods target [bof3-enhanced](https://github.com/raulcorreia7/bof3-enhanced), not Classic. Update
  pack sources in `bof3-modpacks`, validate with the Enhanced runtime, then publish here with
  release notes from `CHANGELOG.md`.
- Retail game fixes go to [bof3-decomp](https://github.com/raulcorreia7/bof3-decomp) `main` by pull
  request first, then sync through `enhanced` into the ports.
- Follow [CONTRIBUTING.md](CONTRIBUTING.md). Run `make doctor` and `make check` (or
  `python3 tools/doctor.py --validate`) before opening a PR.
- Keep this public repository free of game data, retail assets, local paths, generated build output,
  and private repository references.
- **Zero sprawl (Boy Scout rule):** Reuse `Makefile` and `tools/doctor.py` instead of adding wrapper
  scripts, and delete dead files or redundant checks when touching an area.
- **Prose and commit hygiene:** Omit AI co-author trailers, em dashes, en dashes, and spaced double
  hyphens; use sentence-case headings and present tense.
- **Visual proof:** Visual pack releases link to allowlisted visual proof in
  [bof3-previews](https://github.com/raulcorreia7/bof3-previews) (never `bof3-status`): lossless
  WebP stills and 2x crops plus compact `>= 1280x720` `+faststart` H.264/AAC MP4 clips (`<= 3.5 MB`)
  with original engine `--audio-out` audio only (never synthetic audio; `-an` only if genuinely
  silent) and zero redundant GIFs.

## Architecture and limits

- **Unified catalog schema:** `catalog.toml` declares both `schema = 1` and `version = 1` so new
  readers and existing v0.6.4 clients share one catalog. Each `[[packs]]` entry carries `version`,
  `category`, `schema = 1`, HTTPS release `url`, lowercase 64-hex `sha256`, and `bytes`.
- **Retired packs:** `themes` (`themes.pk4`) and `haptic-feedback` (`haptic-feedback.pk4`) are
  retired and rejected by `tools/doctor.py`. Removing `themes.pk4` hides it from live v0.6.4 Browse
  Mods clients as soon as `main` updates; coordinate merges accordingly.
- **Optional 60fps opening movie packs:** Never commit video binaries or placeholder URLs into live
  `[[packs]]`. Use `opening_pack.py` from `bof3-modpacks` to compute the SHA-256 and emit the
  `category = "movie"`, `restart_required = true` entry (256 MiB limit).
