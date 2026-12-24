# Breath of Fire III Enhanced mod packs

[**Download Packs**](https://github.com/raulcorreia7/bof3-mods/releases/latest) ·
[**Get Enhanced**](https://github.com/raulcorreia7/bof3-enhanced/releases/latest) ·
[Downloads Hub](https://github.com/raulcorreia7/bof3-downloads)

Optional `.pk4` packs for *Breath of Fire III* Enhanced: gameplay scripts, lighting and weather
data, and widescreen layouts. This repository holds the catalog behind Enhanced's mod store. Classic
does not load mod packs. Bring your own US PlayStation disc image (`SLUS-00422`); no game assets are
distributed here.

## Quick start

1. In Enhanced, open **Gameplay → Mods** and install packs from the store. The official catalog
   loads by itself.
1. Prefer to install by hand? Download the `.pk4` files you want from the
   [latest release](https://github.com/raulcorreia7/bof3-mods/releases/latest), check them against
   the release checksum file (`SHA256SUMS` through v0.3.0, `SHA256SUMS.txt` after that), and copy
   them into the `mods/` folder beside `bof3-enhanced`. Leave the archives packed; do not unzip
   them.
1. Enable the packs you want under **Gameplay → Mods**.

To update or remove a pack, disable it in **Gameplay → Mods**, close Enhanced, replace or delete the
`.pk4` file in `mods/`, then start Enhanced again.

Menu languages are not mods. Enhanced releases already include the 13-language
`languages/languages.pk4`, and the sources are in
[bof3-modpacks](https://github.com/raulcorreia7/bof3-modpacks). Pick your language under **Gameplay
→ Language**.

The optional `remaster.zip` holds `mods/remaster.pk4` and the offline Remaster generator. Extract it
and follow its `README.md`. New packs use the unified base version `1` (`schema = 1` or
`schema_version = 1`).

## Official packs

| Pack                    | Type              | Description                                                               |
| ----------------------- | ----------------- | ------------------------------------------------------------------------- |
| `battle-chain.pk4`      | Luau v1 script    | Consecutive-win reward chain with pity ramps                              |
| `brightmaps.pk4`        | Data pack         | Spectral brightmap rules and lighting mappings (default enabled)          |
| `elite-affixes.pk4`     | Luau v1 script    | Elite affixes on non-boss random encounters                               |
| `field-triage.pk4`      | Luau v1 script    | Post-battle field recovery helper                                         |
| `master-guard.pk4`      | Luau v1 script    | Master stat protection, faster lessons and Examine odds                   |
| `modern-atmosphere.pk4` | Data pack         | Data-driven lighting, weather and particle presets for seven iconic areas |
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

The opening movie is never bundled in Enhanced releases or stored here. When an optional
`opening-60fps.pk4` release asset is published, register it in `catalog.toml`. Generate the pack
with `bof3-modpacks/opening_pack.py`.

<details>
<summary>Catalog entry for the opening pack</summary>

```toml
[[packs]]
id = "opening-60fps"
name = "Opening Movie 60fps"
description = "Optional 60fps MPEG-1 opening movie pack."
version = "1.0.0"
category = "movie"
schema = 1
restart_required = true
url = "https://github.com/raulcorreia7/bof3-mods/releases/download/<tag>/opening-60fps.pk4"
sha256 = "<64-char-sha256>"
bytes = 0
```

The archive must stay at or below 256 MiB.

</details>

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

## License

The MIT + NO CLAUDE License (MITNC-1.0). See [LICENSE](LICENSE).
