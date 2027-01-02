# Contributing to Mod Packs releases

This is the public release home for BOF3 Enhanced pack archives and `catalog.toml`; pack sources and
build tooling live in `bof3-modpacks`.

## Workspace and branches

- Work in your own topic branch and Git worktree, not in a shared checkout of `main` or `enhanced`:

  ```sh
  git worktree add ../bof3-mods-<topic> -b <topic>
  ```

- Mods target Enhanced, not Classic. Build and test pack changes in `bof3-modpacks`, then update
  `catalog.toml` and release assets here with matching filenames, SHA-256 digests, and byte counts.

- Retail game fixes belong in `bof3-decomp` `main` via pull request first, then sync through
  `bof3-decomp` `enhanced` into the ports.

- Keep release notes in `CHANGELOG.md`, run `make doctor` and `make check` (or
  `python3 tools/doctor.py --validate`), and verify `SHA256SUMS.txt` / `catalog.toml` against the
  uploaded assets before reporting done.

## Pack discussions and PR evidence

- Every official pack has a GitHub Discussion in
  [bof3-mods Discussions](https://github.com/raulcorreia7/bof3-mods/discussions); the
  [pack guide](https://github.com/raulcorreia7/bof3-modpacks/blob/main/docs/mods.md) lists each
  archive with its preview, discussion, reproduction steps, and contribution path.

- Publish new archives as `.zip`. Keep historical `.pk4` links and checksums intact. Change the
  active catalog URL only when the corresponding ZIP download is available and verified.

- Pack changes start in [bof3-modpacks](https://github.com/raulcorreia7/bof3-modpacks); update
  `catalog.toml` and release assets together and keep filenames, SHA-256 digests, and byte counts
  aligned.

- Pull requests include **Links** (pack discussion, preview URL, related public issues or PRs),
  **How to reproduce** (download, verify, install, and test steps), and **How to contribute**
  (files, checks, docs, and follow-up scope). The pull request template mirrors these sections.

- Visual changes also need before/after previews in
  [bof3-previews](https://github.com/raulcorreia7/bof3-previews).

## Engineering rules

- Keep pack boundaries explicit: one pack owns one concern and declares its manifest and schema.
- Prefer small, composable, replaceable packs and data-driven contracts over special cases.
- Validate pack metadata, compatibility, and checksums with plain failure messages.
- Use simple domain-facing names without unnecessary `Bof3`/`BOF3_` prefixes.
- Test catalog URLs, hashes, and byte counts deterministically; never commit game data, retail
  assets, local paths, or build output.
