# Agent guide

This repository publishes public pack archives and `catalog.toml`; pack sources live in
`bof3-modpacks`. Work in your own branch and worktree; never use a shared `main` or `enhanced`
checkout as a workspace.

## Rules

- Keep published pack filenames and versions stable; catalog URLs, SHA-256 digests, and byte
  counts must match the uploaded assets.
- Mods target Enhanced, not Classic. Update pack sources in `bof3-modpacks`, test with the
  Enhanced runtime, then publish here with release notes from `CHANGELOG.md`.
- Keep pack boundaries explicit and composable: one concern per pack, explicit manifests and
  schemas, validation, and plain domain-facing names without unnecessary `Bof3`/`BOF3_` prefixes.
- Retail game fixes belong in `bof3-decomp` `main` via pull request first, then sync through
  `bof3-decomp` `enhanced` into the ports.
- Never commit game data, retail assets, local paths, or generated build output.
