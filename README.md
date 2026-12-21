# Breath of Fire III — Enhanced Mod Packs

[**Download Packs**](https://github.com/raulcorreia7/bof3-mods/releases/latest) · [**Get Enhanced**](https://github.com/raulcorreia7/bof3-enhanced/releases/latest) · [Downloads Hub](https://github.com/raulcorreia7/bof3-downloads)

Optional `.pk4` packs for *Breath of Fire III* Enhanced. Classic does not load mod packs. Bring your own US PlayStation disc image (`SLUS-00422`); no game assets are distributed here.

## Installation

1. Download the `.pk4` files you want from the [latest release](https://github.com/raulcorreia7/bof3-mods/releases/latest) and verify them against the release checksum manifest (`SHA256SUMS` through v0.3.0; future releases use `SHA256SUMS.txt`).
2. Copy the `.pk4` files into the `mods/` folder beside `bof3-enhanced` (leave the `.pk4` archives intact — do not unzip them).
3. Launch Enhanced, open **Gameplay → Mods**, and enable the packs you want.

> **Languages**: Enhanced already bundles `languages/languages.pk4` (13 menu languages) out of the box — select your language in **Gameplay → Language**. The standalone `languages.pk4` in releases is provided for translators and manual updates.

The optional `remaster.zip` contains `mods/remaster.pk4` plus the offline Remaster generator. Its
`schema_version = 2` profiles require Enhanced 0.6.0 or newer. Extract the kit and follow its
`README.md`.

## Updating or Removing a Pack

1. Disable the pack in **Gameplay → Mods** and close Enhanced.
2. Replace or delete the `.pk4` file in `mods/`.
3. Restart Enhanced and re-enable the pack if updated.

## Official Packs

| Pack | Type | Description |
| --- | --- | --- |
| `battle-chain.pk4` | Luau v1 script | Consecutive-win reward chain with pity ramps |
| `elite-affixes.pk4` | Luau v1 script | Elite affixes on non-boss random encounters |
| `field-triage.pk4` | Luau v1 script | Post-battle field recovery helper |
| `haptic-feedback.pk4` | Luau v1 script | Controller rumble cues for gameplay and UI events |
| `master-guard.pk4` | Luau v1 script | Master stat protection, faster lessons and Examine odds |
| `second-wind.pk4` | Luau v1 script | Low-HP comeback recovery mechanic |
| `seeded-remix.pk4` | Luau v1 script | Seeded omens, shop price swings and larger stacks |
| `shared-training.pk4` | Luau v1 script | Bench party experience sharing |
| `tactical-hard.pk4` | Luau v1 script | Tougher enemies and tactical victory loot |
| `themes.pk4` | Overlay themes | Six UI palettes (Black Lantern, Lagoon, Solstice, Orchid, Christmas, 30th Anniversary) |
| `languages.pk4` | Overlay languages | 13 menu language catalogs with regional font sheets |

[Contributor workflow and engineering rules](CONTRIBUTING.md) · [Agent guide](AGENTS.md)

## License

The MIT + NO CLAUDE License (MITNC-1.0). See [LICENSE](LICENSE).
