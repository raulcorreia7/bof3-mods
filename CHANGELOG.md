# Mod pack changelog

## 0.3.0 · 2026-12-20

- Added six script packs: Battle Chain, Elite Affixes, Haptic Feedback, Master Guard, Seeded Remix
  and Tactical Hard Mode. All nine script packs use strict named-type Luau and deflated archives.
- Added the 4× texture pack builder (`texture_pack.py`) and canonical `schema_version = 2`
  Remaster profiles in `remaster.zip`.
- Refreshed `catalog.toml` with download URLs, SHA-256 digests and byte counts for all 11 official
  packs.

## 0.2.1 · 2026-12-15

- Shipped five validated packs: `field-triage.pk4`, `second-wind.pk4`, `shared-training.pk4`,
  `themes.pk4` and `languages.pk4`.
- Removed the legacy `bounty`, `nightfall`, `teepo` and `wildcard` script packs.

## 0.2.0 · 2026-12-15

- Bundled the 13 language catalogs as `languages.pk4` and the six themes as `themes.pk4`.
- Added the Remaster kit and Mod API v1 ports of the gameplay scripts.

## 0.1.0-rc.2 · 2026-12-13

- The 31 archives include 18 optional packs and 13 menu languages. Enhanced RC2 already includes the language set. Choose **Game → Language** to switch offline.
- Each language covers 337 keys. Japanese, Korean, Simplified and Traditional Chinese, Russian and Polish include additional glyphs and font licenses. Dialogue still comes from the original disc.
- Field Triage restores HP and AP after hard battles. Shared Training offsets part of the EXP split using the surviving party count. Both work alongside other scripts within the game's reward limits.
- All eight runtime scripts pass strict Luau analysis. Re-enable Teepo Scout after updating its annotations.
- Christmas and anniversary emblems now live separately from generator code. Existing palettes and artwork are preserved.
- Use Enhanced desktop RC2 for language selection and the in-game store. Older installations can still use compatible packs manually.

## Store catalog · 2026-12-13

- Published the official store catalog with download URLs, SHA-256 digests and byte counts for all
  16 RC1 packs. The README documents custom store lists and how to opt out.

## 0.1.0-rc.1 · 2026-12-13

- Six portable scripts can run together. Nightfall adds six vows, shrines, escalating challenges
  and seeded events. Teepo Scout, Bounty, Wildcard, Auto Battle and Second Wind work independently.
- Five selectable Ember profiles cover 2× and 4× rendering, selective glow, flash reduction
  and contrast-adaptive sharpening. Profiles restore previous settings when disabled.
- Five overlay themes include Christmas and 30th Anniversary with separate pixel textures
  inside their own PK4 mounts.
- Enhanced desktop RC1 supports live selection. Older direct plugin launches still work for
  compatible hooks. Use a separate save folder for a modded run.
