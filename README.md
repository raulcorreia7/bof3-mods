# Enhanced modpacks

Use the [Enhanced desktop release](https://github.com/raulcorreia7/bof3-downloads/releases)
and your own US game disc. Download trusted PK4s from the
[separate mod releases](https://github.com/raulcorreia7/bof3-mods/releases).
Copy them into the `mods` folder beside the executable and open **Game → Mods**.
On desktop builds with **Game → Mod Store**, browse the official catalog in the game.
New packs start disabled. Choose one display profile, one theme and any combination of scripts.
Changing a pack's payload requires enabling it again.

## Configure stores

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

## Choose a pack

| Pack | What changes |
| --- | --- |
| **Ember HD** | Choose Light, HD, Comfort, Aurora or Prism. Aurora adds a violet and gold glow mask. |
| **Overlay themes** | Lagoon, Solstice, Orchid, Christmas and 30th Anniversary each replace the previous theme. |
| **Nightfall** | Take on seeded challenges, vows, shrines and risk-reward events across your existing playthrough. |
| **Teepo Scout** | Get field tips and post-battle advice. The party roster stays the same. |
| **Auto Battle** | Start Auto for eligible random encounters. Manual input takes priority. |
| **Second Wind** | Recover party HP and AP following a victory. |
| **Bounty** | Double eligible EXP and Zenny within the game's adjustment limits. |
| **Wildcard** | Roll a seeded prize or penalty after each fight. |

## Try a single run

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

## Files

Download individual PK4s under Releases. Each contains its own guide and script or profile.
Keep the archives intact when installing. The store catalog and documentation are available in this repository.
