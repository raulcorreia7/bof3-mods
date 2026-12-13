# Breath of Fire III | Enhanced mods

[**Get the packs**](https://github.com/raulcorreia7/bof3-mods/releases) · [Get Enhanced](https://github.com/raulcorreia7/bof3-downloads/releases) · [Changes](CHANGELOG.md) · [Store catalog](catalog.toml)

Try one pack or build a combination. Each download is an independent PK4 with an included guide.
You need Enhanced and your own US game disc. Classic skips these packs.

## Players

**Looking for a language?** Open **Game → Language**. Enhanced RC2 already includes the full set.
The language files here are standalone copies for translators and manual installation.

1. **Browse** in Enhanced desktop RC2 under **Game → Mod Store → Refresh Catalog**. The store connects only on request.
2. **Install** a pack after checking its source and description. Enhanced verifies its size, SHA-256 digest and pack identity. It leaves the pack disabled.
3. **Enable** the pack in **Game → Mods**. Combine any scripts with one profile, one theme and one language. Toggling a script off stops future callbacks. Rewards already saved remain in the game.

> **Offline installation** · Copy trusted PK4s into `mods/` beside the executable and restart Enhanced. Leave the archives intact. The game scans the first 32 regular PK4s by filename. Duplicate IDs are skipped.

### Update or remove a pack

Disable the pack and close Enhanced. Back up the old PK4 outside `mods/`, then replace or remove it.
The store never overwrites an installed pack. Re-enable changed payloads in **Mods**.
Keep your memory cards, manual saves and their `.mods` files together when backing up.

## Choose a pack

| Pack | What changes |
| --- | --- |
| **Overlay languages** | Thirteen catalogs cover 337 keys each. Select them offline in Enhanced RC2. The original game dialogue stays unchanged. |
| **Ember HD** | Choose Light, HD, Comfort, Aurora or Prism. Aurora adds a violet and gold glow mask. |
| **Overlay themes** | Lagoon, Solstice, Orchid, Christmas and 30th Anniversary each replace the previous theme. |
| **Nightfall** | Take on seeded challenges, vows, shrines and risk-reward events across your existing playthrough. |
| **Teepo Scout** | Get field tips and post-battle advice. The party roster stays the same. |
| **Auto Battle** | Start Auto for eligible random encounters. Manual input takes priority. |
| **Second Wind** | Recover party HP and AP following a victory. |
| **Bounty** | Double eligible EXP and Zenny within the game's adjustment limits. |
| **Field Triage** | Restore party HP and AP after a casualty or a drawn-out fight with heavy damage. |
| **Shared Training** | Earn back part of the EXP split between surviving party members. |
| **Wildcard** | Roll a seeded prize or penalty after each fight. |

## Try a single run on Linux

Create a separate save folder. Replace the disc path and use the pack IDs you want.
Explicit selections ignore your saved mod list for that run.

```sh
mkdir -p nightfall-saves
BOF3_SAVE_DIR="$PWD/nightfall-saves" ./bof3-enhanced "/path/to/game.cue" \
  --mods-dir ./mods --mod ember-hd --mod lagoon --mod nightfall --mod teepo \
  --mod bounty --mod second-wind --mod auto-battle --mod wildcard --victory-seed 42
```

All scripts see the same battle result. The host applies the sum once, limited to a change
of 1,000 in each direction per reward. Disabling a script stops its future events. Keep a
backup because rewards and recovery already saved remain in the game. Keep manual state
files and their `.mods` sidecars together. A sidecar records the selected pack fingerprints
and seed and cannot load code.

Classic and Enhanced's `--vanilla` mode skip these packs. The portable scripts keep the existing story, maps
and enemies. The HD profiles process your disc artwork at runtime.

## Mod authors and store operators

Each archive has a root `mod.toml` with `api_version = 1`. Gameplay code belongs in
`scripts/plugin.luau` and starts with `--!strict`. Translations live in
`assets/localization.toml`. See the **packs**, **plugin-luau** and **localization** guides
under `docs/` in the Enhanced desktop archive for a first mod, supported events and examples.

### Configure stores

Enhanced uses the [official catalog](catalog.toml) by default. To choose stores, create
`mod-stores.toml` beside your v1 settings file, normally `bof3.toml`. This file replaces the
built-in list. Add up to four `[[stores]]` entries with a display `name` and an HTTPS catalog
`url`. If multiple stores list the same pack ID, the first store's entry wins.

```toml
version = 1

[[stores]]
name = "Official BOF3 mods"
url = "https://raw.githubusercontent.com/raulcorreia7/bof3-mods/main/catalog.toml"
```

To opt out of all stores, use this configuration instead.

```toml
version = 1
stores = []
```

### Host a catalog

Use the [live catalog](catalog.toml) as a template. Publish each PK4 and its index over HTTPS.
Use one immutable URL per version, the exact byte count and a lowercase SHA-256 digest of the
published bytes. Update the index after verifying the downloads. Test using a separate save
folder before sharing. A catalog operator controls its own hashes, so add only sources you trust.
