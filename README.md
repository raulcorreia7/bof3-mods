# Breath of Fire III Enhanced mod packs

[**Download Packs**](https://github.com/raulcorreia7/bof3-mods/releases/latest) ·
[**Get Enhanced**](https://github.com/raulcorreia7/bof3-enhanced/releases/latest) ·
[**Previews**](https://raulcorreia7.github.io/bof3-previews/) ·
[Downloads Hub](https://github.com/raulcorreia7/bof3-downloads)

Optional `.pk4` packs for *Breath of Fire III* Enhanced: gameplay scripts, lighting and weather
data, and widescreen layouts. This repository holds the catalog behind Enhanced's mod store. Classic
does not load mod packs. Bring your own US PlayStation disc image (`SLUS-00422`) to play Enhanced;
no retail disc tracks or executables are distributed here.

## 30-second quick install

- **Option 1 (Easiest: In-game mod store):** Open **Gameplay → Mods → Browse** in Enhanced. It loads
  `catalog.toml` from this repository automatically for one-click install.
- **Option 2 (One-folder manual install):** Download the `.pk4` files you want from the
  [latest release](https://github.com/raulcorreia7/bof3-mods/releases/latest), verify them against
  the release checksum file (`SHA256SUMS` through v0.3.0, `SHA256SUMS.txt` after that), and copy
  them into the `mods/` folder beside `bof3-enhanced`. Leave the archives packed; do not unzip them.
  Enable packs under **Gameplay → Mods**.

To update or remove a pack, disable it in **Gameplay → Mods**, close Enhanced, replace or delete the
`.pk4` file in `mods/`, then start Enhanced again.

Enhanced releases already include the 13-language `languages/languages.pk4`, and the sources are in
[bof3-modpacks](https://github.com/raulcorreia7/bof3-modpacks). The store also lists `languages.pk4`
for manual installs and older builds. Pick your language under **Gameplay → Language**. New packs
use the unified base version `1` (`schema = 1` or `schema_version = 1`).

## Official packs

| Pack                    | Type              | Description                                                               |
| ----------------------- | ----------------- | ------------------------------------------------------------------------- |
| `battle-chain.pk4`      | Luau v1 script    | Consecutive-win reward chain with pity ramps                              |
| `brightmaps.pk4`        | Data pack         | Spectral brightmap rules and lighting mappings (default enabled)          |
| `elite-affixes.pk4`     | Luau v1 script    | Elite affixes on non-boss random encounters                               |
| `field-triage.pk4`      | Luau v1 script    | Post-battle field recovery helper                                         |
| `master-guard.pk4`      | Luau v1 script    | Master stat protection, faster lessons and Examine odds                   |
| `modern-atmosphere.pk4` | Data pack         | Data-driven lighting, weather and particle presets for seven iconic areas |
| `opening-60fps.pk4`     | Movie pack        | Optional 60fps 1080p MPEG-1 opening movie (restart required)              |
| `second-wind.pk4`       | Luau v1 script    | Low-HP comeback recovery mechanic                                         |
| `seeded-remix.pk4`      | Luau v1 script    | Seeded omens, shop price swings and larger stacks                         |
| `shared-training.pk4`   | Luau v1 script    | Bench party experience sharing                                            |
| `tactical-hard.pk4`     | Luau v1 script    | Tougher enemies and tactical victory loot                                 |
| `widescreen-hud.pk4`    | Data pack         | Aspect-aware Hor+ HUD layouts and 9-slice UI skins (default enabled)      |
| `languages.pk4`         | Overlay languages | 13 menu language catalogs with regional font sheets                       |

The legacy `themes.pk4` ("Overlay themes") bundle and `haptic-feedback.pk4` ("Haptic Feedback",
superseded by Enhanced's native multi-phase haptics engine, `schema = 1` TOML profiles, and
`haptics.play` scripting API) have been retired from `catalog.toml`. Custom user theme packs remain
supported locally in Enhanced.

## Optional 60fps opening movie pack

The opening movie is never bundled in Enhanced desktop or Android releases or stored in Git. Install
`opening-60fps.pk4` directly from **Gameplay → Mods → Browse** (or copy it from the
[latest release](https://github.com/raulcorreia7/bof3-mods/releases/latest) into `mods/`), select
`auto` or `1080` under **Display → Opening Movie**, and restart Enhanced.

The standalone raw 1080p 60fps video (`opening-1080p-60fps.mp4`) is also attached directly to the
release for standalone playback or custom packs built with `bof3-modpacks/opening_pack.py` (256 MiB
pack limit).

## Maintainers

Run the catalog and repository checks locally before opening a pull request:

```sh
make doctor
make validate
make check
```

On Windows without `make`, run Python directly:

```powershell
python tools/doctor.py --doctor
python tools/doctor.py --validate
```

[Contributor workflow and engineering rules](CONTRIBUTING.md) · [Agent guide](AGENTS.md)

## Provenance

This project and the underlying [bof3-decomp](https://github.com/raulcorreia7/bof3-decomp)
decompilation started over from a clean slate and contain no code from `loopyd`. Earlier work by
`loopyd` prior to that restart was limited in scope, consisting mainly of an EMI extractor
(`emi-ex`) alongside early code that required continuous cleanup and removal rather than being
carried forward.

Separately, [loopyd/bof3-decompilation](https://github.com/loopyd/bof3-decompilation) is an
unauthorized external project published from a snapshot of private `rebof3-simple` work (its
earliest 324 commits from April to July 2026 are authored by `raulcorreia7`) without permission. A
pull request to remove that private infrastructure
([loopyd/bof3-decompilation#2](https://github.com/loopyd/bof3-decompilation/pull/2)) was closed
without being merged. That repository is unaffiliated with this project.

## License

MIT + NO CLAUDE License (MITNC-1.0). See [LICENSE](LICENSE).
