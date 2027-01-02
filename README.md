# Breath of Fire III Enhanced mod packs

[**Download Packs**](https://github.com/raulcorreia7/bof3-mods/releases/latest) ·
[**Get Enhanced**](https://github.com/raulcorreia7/bof3-enhanced/releases/latest) ·
[**Previews**](https://raulcorreia7.github.io/bof3-previews/) ·
[Downloads Hub](https://github.com/raulcorreia7/bof3-downloads)

Optional ZIP packs for *Breath of Fire III* Enhanced: lighting rules, localization catalogs,
widescreen UI and HUD layouts, and an optional 60fps opening movie. This repository holds the
catalog behind Enhanced's mod store. Classic does not load mod packs. Bring your own US PlayStation
disc image (`SLUS-00422`) to play Enhanced; no retail disc tracks or executables are distributed
here.

Every official pack has a GitHub Discussion in
[this repository's Discussions](https://github.com/raulcorreia7/bof3-mods/discussions); the
[pack guide](https://github.com/raulcorreia7/bof3-modpacks/blob/main/docs/mods.md) lists each
archive with its preview, discussion, reproduction steps, and contribution path.

## 30-second quick install

- **Option 1 (Easiest: In-game mod store):** Open **Gameplay → Mods → Browse** in Enhanced. It loads
  `catalog.toml` from this repository automatically for one-click install.
- **Option 2 (One-folder manual install):** Download the archives you want from the
  [latest release](https://github.com/raulcorreia7/bof3-mods/releases/latest), verify them against
  the release checksum file (`SHA256SUMS` through v0.3.0, `SHA256SUMS.txt` after that), and copy
  them into the `mods/` folder beside `bof3-enhanced`. Leave the archives packed; do not unzip them.
  Enable packs under **Gameplay → Mods**.

To update or remove a pack, disable it in **Gameplay → Mods**, close Enhanced, replace or delete the
archive in `mods/`, then start Enhanced again.

Enhanced releases already include the 13-language `languages/languages.pk4`, and the sources are in
[bof3-modpacks](https://github.com/raulcorreia7/bof3-modpacks). The store also lists `languages.pk4`
for manual installs and older builds. Pick your language under **System → Language & Packs →
Language**. New packs use the unified base version `1` (`schema = 1` or `schema_version = 1`).

## Modern HD and pack verification

Choose the built-in Modern HD preset or Diorama scene preset in Enhanced. Brightmaps and Widescreen
UI & HUD are enabled by default. Languages and the opening movie are optional. Use the
[active catalog](https://github.com/raulcorreia7/bof3-mods/blob/main/catalog.toml) for the current
selection. The catalog attached to v0.4.0 also lists retired packs.

The v0.4.0 language archive predates the
[expanded interface catalogs](https://github.com/raulcorreia7/bof3-modpacks/pull/70). To preview the
newer strings and fonts, build from
[pack sources](https://github.com/raulcorreia7/bof3-modpacks/blob/main/docs/building.md) and attach
the resulting language archive in Studio. The release checksum applies only to the published
archive. Compare the
[font and UI captures](https://raulcorreia7.github.io/bof3-previews/?track=modern-font).

## Official packs

Use `.zip` for new packs. The current v0.4.0 downloads use the older `.pk4` extension for ZIP
archives. Enhanced and Studio read both. Verify the original download before renaming it. For
example, `brightmaps.pk4` can become `brightmaps.zip` without extracting or repacking it. Keep one
copy of each pack installed.

| v0.4.0 download      | Axis     | Description                                                          | Discuss                                                         |
| -------------------- | -------- | -------------------------------------------------------------------- | --------------------------------------------------------------- |
| `brightmaps.pk4`     | lighting | Spectral brightmap rules and lighting mappings (default enabled)     | [#18](https://github.com/raulcorreia7/bof3-mods/discussions/18) |
| `languages.pk4`      | language | 13 menu language catalogs with regional font sheets                  | [#21](https://github.com/raulcorreia7/bof3-mods/discussions/21) |
| `opening-60fps.pk4`  | movie    | Optional 60fps 1080p MPEG-1 opening movie (restart required)         | [#24](https://github.com/raulcorreia7/bof3-mods/discussions/24) |
| `widescreen-hud.pk4` | ui       | Aspect-aware Hor+ HUD layouts and 9-slice UI skins (default enabled) | [#29](https://github.com/raulcorreia7/bof3-mods/discussions/29) |

The four active packs own separate axes and compose in any subset with zero conflicts: lighting,
language, movie, and UI. The historical v0.4.0 release retains earlier gameplay, atmosphere, theme,
and haptic archives for older builds; they are retired and absent from `catalog.toml`. Custom user
theme packs remain supported locally in Enhanced.

## Optional 60fps opening movie pack

The opening movie is never bundled in Enhanced desktop or Android releases or stored in Git. Install
`opening-60fps.pk4` directly from **Gameplay → Mods → Browse** (or copy it from the
[latest release](https://github.com/raulcorreia7/bof3-mods/releases/latest) into `mods/`), select
`auto` or `1080` under **Display → Opening Movie**, and restart Enhanced.

The standalone raw 1080p 60fps video (`opening-1080p-60fps.mp4`) is also attached directly to the
release for standalone playback or custom packs built with `bof3-modpacks/opening_pack.py` (256 MiB
pack limit).

## Previews

- [BOF3 Previews workbench](https://raulcorreia7.github.io/bof3-previews/): live before/after
  captures for the mod store UI, lighting, and locales.
- No preview image is committed in this repository.

## Maintainers

Clone the repository and run the catalog and repository checks locally before opening a pull
request. Python 3.11+ and `git` are required. The catalog checks use the Python standard library;
`make release-check` uses `kacl-cli` when installed or the pinned `uvx` fallback, and the repository
ships no lockfile.

```sh
git clone https://github.com/raulcorreia7/bof3-mods.git
cd bof3-mods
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
