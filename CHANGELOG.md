# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), and this project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Clarified in `README.md` and `catalog.toml` that Enhanced bundles the language pack while the
  store also lists it for older builds, and named the regional Portuguese and Chinese variants in
  the 13-language description. Updated `CONTRIBUTING.md` to name `SHA256SUMS.txt`.

## [0.4.0] - 2026-12-25

### Added

- Added the optional `opening-60fps.pk4` 1080p 60fps MPEG-1 opening movie pack to `catalog.toml` and
  `README.md`, plus the standalone raw 1080p 60fps video release asset (`opening-1080p-60fps.mp4`).

### Changed

- Refreshed `languages.pk4`, `brightmaps.pk4`, and `widescreen-hud.pk4` from `bof3-modpacks` 0.6.1
  and pinned all 13 `catalog.toml` pack URLs, SHA-256 digests, and byte counts to `v0.4.0`.
- Rewrote the `README.md` quick start around the in-game mod store and dropped the outdated claim
  that Enhanced releases do not bundle `languages.pk4`.

## [0.4.0-rc.1] - 2026-12-22

### Added

- Added `brightmaps.pk4` (default enabled), `modern-atmosphere.pk4` and `widescreen-hud.pk4`
  (default enabled) to `catalog.toml` and `README.md`.
- Added optional boolean `default_enabled` validation to `tools/doctor.py`.

### Changed

- Refreshed `catalog.toml` with `v0.4.0-rc.1` download URLs, reproducible SHA-256 digests and exact
  byte counts for all 12 official packs.
- Updated `tools/doctor.py` to reject retired `haptic-feedback` alongside `themes`.

### Removed

- Retired `haptic-feedback.pk4` from `catalog.toml` and `README.md`; controller haptics are handled
  natively by Enhanced's multi-phase haptics engine, `schema = 1` TOML profiles, and the
  `haptics.play` scripting API.

## [0.3.0] - 2026-12-20

### Added

- Added six script packs: Battle Chain, Elite Affixes, Haptic Feedback, Master Guard, Seeded Remix
  and Tactical Hard Mode. All nine script packs use strict named-type Luau and deflated archives.
- Added the 4× texture pack builder (`texture_pack.py`) and canonical `schema_version = 2` Remaster
  profiles in `remaster.zip`.

### Changed

- Refreshed `catalog.toml` with download URLs, SHA-256 digests and byte counts for all 11 official
  packs.

## [0.2.1] - 2026-12-15

### Added

- Shipped five validated packs: `field-triage.pk4`, `second-wind.pk4`, `shared-training.pk4`,
  `themes.pk4` and `languages.pk4`.

### Removed

- Removed the legacy `bounty`, `nightfall`, `teepo` and `wildcard` script packs.

## [0.2.0] - 2026-12-15

### Added

- Added the Remaster kit and Mod API v1 ports of the gameplay scripts.

### Changed

- Bundled the 13 language catalogs as `languages.pk4` and the six themes as `themes.pk4`.

## [0.1.1] - 2026-12-13

### Changed

- The 13 menu languages now ship as one `languages.pk4` bundle instead of 13 per-language packs.
  Entry IDs stay `locale-*`, so saved choices are unchanged. The bundle is not a Mod Store pack.
- The six overlay themes now ship as one `themes.pk4` bundle instead of six per-theme packs. Entry
  IDs stay the former pack IDs, so saved theme choices are unchanged. The bundle is not a Mod Store
  pack; Enhanced reads bundle entries in `mods/` next to the single packs.
- Bounty pays more as the road goes on: the base bonus grows at battles 40 and 80, High-stakes
  contracts upgrade more often, and their premium keeps doubling to rank six.
- Shared Training now pays every survivor the full solo EXP share, silently.
- All menu languages now cover the scaling, encounter, battle-chance, stat-scaling and
  infinite-resource cheat settings, with regenerated bitmap fonts.

### Removed

- Removed Teepo Scout, Wildcard and Field Triage, the Ember Aurora and Ember Comfort profiles, and
  Nightfall's legacy Expedition configurations. The catalog drops from 19 packs to 8.
- Auto Battle no longer pays victory drills; it starts Auto battles and warns at low HP.

## [0.1.0] - 2026-12-13

### Added

- The 32 archives include 19 optional packs and 13 menu languages. Enhanced 0.1.0 already includes
  the language set. Choose **Game → Language** to switch offline.
- Each language covers the full Enhanced settings catalog, synced with the current menu labels and
  cheat settings. Japanese, Korean, Simplified and Traditional Chinese, Russian and Polish include
  additional glyphs and font licenses. Dialogue still comes from the original disc.
- All runtime scripts pass strict Luau analysis and reproducible pack builds.
- Use Enhanced 0.1.0 for language selection and the in-game store. Older installations can still use
  compatible packs manually.

## [0.1.0-rc.2] - 2026-12-13

### Added

- The 31 archives include 18 optional packs and 13 menu languages. Enhanced RC2 already includes the
  language set. Choose **Game → Language** to switch offline.
- Each language covers 337 keys. Japanese, Korean, Simplified and Traditional Chinese, Russian and
  Polish include additional glyphs and font licenses. Dialogue still comes from the original disc.
- Field Triage restores HP and AP after hard battles. Shared Training offsets part of the EXP split
  using the surviving party count. Both work alongside other scripts within the game's reward
  limits.
- All eight runtime scripts pass strict Luau analysis. Re-enable Teepo Scout after updating its
  annotations.
- Christmas and anniversary emblems now live separately from generator code. Existing palettes and
  artwork are preserved.
- Published the official store catalog with download URLs, SHA-256 digests and byte counts for all
  16 RC1 packs. The README documents custom store lists and how to opt out.
- Use Enhanced desktop RC2 for language selection and the in-game store. Older installations can
  still use compatible packs manually.

## [0.1.0-rc.1] - 2026-12-13

### Added

- Six portable scripts can run together. Nightfall adds six vows, shrines, escalating challenges and
  seeded events. Teepo Scout, Bounty, Wildcard, Auto Battle and Second Wind work independently.
- Five selectable Ember profiles cover 2× and 4× rendering, selective glow, flash reduction and
  contrast-adaptive sharpening. Profiles restore previous settings when disabled.
- Five overlay themes include Christmas and 30th Anniversary with separate pixel textures inside
  their own PK4 mounts.
- Enhanced desktop RC1 supports live selection. Older direct plugin launches still work for
  compatible hooks. Use a separate save folder for a modded run.

[0.1.0]: https://github.com/raulcorreia7/bof3-mods/compare/v0.1.0-rc.2...v0.1.0
[0.1.0-rc.1]: https://github.com/raulcorreia7/bof3-mods/releases/tag/v0.1.0-rc.1
[0.1.0-rc.2]: https://github.com/raulcorreia7/bof3-mods/compare/v0.1.0-rc.1...v0.1.0-rc.2
[0.1.1]: https://github.com/raulcorreia7/bof3-mods/compare/v0.1.0...v0.1.1
[0.2.0]: https://github.com/raulcorreia7/bof3-mods/compare/v0.1.1...v0.2.0
[0.2.1]: https://github.com/raulcorreia7/bof3-mods/compare/v0.2.0...v0.2.1
[0.3.0]: https://github.com/raulcorreia7/bof3-mods/compare/v0.2.1...v0.3.0
[0.4.0]: https://github.com/raulcorreia7/bof3-mods/compare/v0.4.0-rc.1...v0.4.0
[0.4.0-rc.1]: https://github.com/raulcorreia7/bof3-mods/compare/v0.3.0...v0.4.0-rc.1
[unreleased]: https://github.com/raulcorreia7/bof3-mods/compare/v0.4.0...HEAD
