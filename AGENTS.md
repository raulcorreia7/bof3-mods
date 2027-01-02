# Agent guide

## Repo scope, ownership, and entry points

- `bof3-mods` publishes public pack archives and `catalog.toml`. Pack sources, localization, and
  build tools live in [bof3-modpacks](https://github.com/raulcorreia7/bof3-modpacks); the runtime
  lives in [bof3-enhanced](https://github.com/raulcorreia7/bof3-enhanced).
- Read [README.md](README.md) and [CONTRIBUTING.md](CONTRIBUTING.md) before changing a catalog
  entry, archive, or release note.
- Entry points: `make doctor`, `make validate`, `make lint`, `make test`, `make release-check`, and
  `make check` (`tools/doctor.py` validates catalog integrity, archives, hashes, and README
  alignment; `tests/test_doctor.py` covers validator behavior; `ruff.toml` configures Python lint
  and format rules; [SECURITY.md](SECURITY.md) covers vulnerability reporting).
- `catalog.toml` declares `schema = 1` and `version = 1`. Each `[[packs]]` entry carries `name`,
  `description`, SemVer `version`, `category`, `schema = 1`, `default_enabled`, `tags`, optional
  `conflicts`, optional Factorio-style `dependencies` (`<id>`, `? <id>`, `(?) <id>`, `~ <id>`,
  `! <id>`, with optional version constraint), optional `meta_pack = true`, and (unless it is a
  virtual meta-pack with no artifact fields) an HTTPS release `url` ending in `.zip` (or legacy
  `.pk4`), lowercase 64-hex `sha256`, and positive `bytes`. Shared categories are allowed so
  composable mods and meta-packs can build on each other without rigid category walls.
- Retired packs (historical gameplay, atmosphere, theme, and haptic ids) are rejected by
  `tools/doctor.py`. `conflicts`, when set, must be symmetric. Optional 60fps opening movie entries
  use `opening_pack.py` from `bof3-modpacks` and `category = "movie"` with
  `restart_required = true`.

## Engineering and craft rules

- Fix root causes in pack sources or catalog validation instead of patching published metadata or
  adding compatibility shims; leave zero debt, slop, or duplication in touched areas.
- Design shallow interfaces over deep implementations. Keep functions cohesive and small, target CCN
  `<= 15`, and never exceed 25.
- Ablate aggressively: delete dead files, redundant scripts or wrappers, duplicate checks, and
  low-value or tautological tests. Reuse `Makefile` and `tools/doctor.py`; keep tests lean,
  deterministic, and behavioral.
- Prefer the standard library and native tools (`rg`, `fd`, `ast-grep`, `python3`, `git`) over new
  dependencies or custom wrappers.
- Keep release records single-responsibility and data-driven with privacy-safe metadata;
  `tools/doctor.py` is the single validator.
- Prefer explicit CLI flags and Make variables over new environment variables when adding
  configuration.
- Keep published pack filenames and versions stable; catalog URLs, SHA-256 digests, and byte counts
  must match uploaded assets. Never commit video binaries or placeholder URLs into live `[[packs]]`.
- Keep crystal materials subtly reactive with hue-locked emissive glow (`<= 2 deg` drift) and
  dielectric Fresnel sheen, never changing authored colors, flat, dead, or green/white.
- Keep HUD and UI packs entirely 1:1 to retail BOF3 behavior, look, sound, and feel, including
  navigation, cursor cadence, authentic SPU SFX, real disc textures, and CLUTs; layer modern,
  accessible, moddable, resolution-independent capabilities for 4:3 to 32:9 and 1280x800 cleanly on
  top.
- Keep prose present tense with sentence-case headings, one fact per home, and no changelog or
  last-updated sections inside guides.

## Previewing changes and PR previews

- Visual pack releases link to allowlisted proof in the shared
  [bof3-previews](https://github.com/raulcorreia7/bof3-previews) workbench, never `bof3-status`.
- Preview metadata lives in `public/previews/site.json` and `public/previews/catalog.json`
  (`schema: 1`, `share.summary`, `share.og`, and declarative `repro` steps), with media under
  `public/previews/`; adding or updating a preview is pure data with zero code edits to the
  workbench.
- In `bof3-previews`, run `make preview` for the local gallery and `make preview-pr PR=<N>` to
  inspect a pull request bundle. Link the live track and reproduction steps in release notes and
  pull requests.
- Matched proofs use lossless WebP stills and 2x crops plus 6-12 second full-arc MP4 clips at
  `>= 1280x720`: Before lead-in, During effect and impact, then After with reaction and settle,
  `<= 8 MB`, `+faststart` H.264/AAC with real `--audio-out` audio and zero redundant GIFs.

## Worktrees, gates, privacy, and commits

- Work in a topic branch and worktree outside `/tmp`
  (`git worktree add ../bof3-mods-<topic> -b <topic>`), set `core.fsmonitor=false`, and never edit
  shared `main` or `enhanced` checkouts as a workspace.
- Shift left with the narrowest local gates: run `make doctor`, `make validate`, `make lint`,
  `make test`, `make check`, `make format-check`, and `ripwire --quality-delta` before merge; keep
  CI and `CONTRIBUTING.md` aligned with these commands.
- Group related edits into one consolidated pull request. Use independent visual and adversarial QA.
- Public privacy boundary: never commit or name game data, retail assets, local filesystem paths,
  home directories, retail disc paths, or private repositories and runner names.
- Author commits naturally as the repository owner. Use no AI co-author trailers, no em or en
  dashes, and no spaced double-hyphen separators. Never amend, force-push, or rewrite history.
