#!/usr/bin/env python3
"""Cross-OS prerequisite check and catalog validator for bof3-mods."""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from dataclasses import dataclass, field
from pathlib import Path

# Guard users running Python < 3.11 before importing tomllib.
if sys.version_info < (3, 11):  # noqa: UP036
    raise SystemExit(
        f"bof3-mods requires Python 3.11 or newer (found "
        f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro})."
    )

import tomllib

ROOT = Path(__file__).resolve().parent.parent
RELEASE_PREFIX = "https://github.com/raulcorreia7/bof3-mods/releases/download/"
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
PLACEHOLDER_RE = re.compile(r"<[^>]+>")
TAG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
_SEMVER_CORE = (
    r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
)
SEMVER_RE = re.compile(rf"^{_SEMVER_CORE}$")
DEP_RE = re.compile(
    rf"^(?:(?P<prefix>\(\?\)|[?!~])\s+)?(?P<id>[a-z0-9][a-z0-9-]*)"
    rf"(?:\s+(?P<op>>=|<=|==|>|<)\s+(?P<ver>{_SEMVER_CORE}))?$"
)
SUPPORTED_EXTENSIONS = (".zip", ".pk4")
REQUIRED_FILES = ("catalog.toml", "README.md", "CHANGELOG.md", "LICENSE")
RETIRED_PACK_IDS = frozenset(
    {
        "themes",
        "haptic-feedback",
        "battle-chain",
        "elite-affixes",
        "field-triage",
        "master-guard",
        "modern-atmosphere",
        "second-wind",
        "seeded-remix",
        "shared-training",
        "tactical-hard",
    }
)
BASE_PACK_KEYS = (
    "id",
    "name",
    "description",
    "version",
    "category",
    "schema",
    "default_enabled",
    "tags",
)
ARTIFACT_PACK_KEYS = ("url", "sha256", "bytes")
_PREFIX_KIND = {"": "req", "?": "opt", "(?)": "opt", "!": "conflict", "~": "unordered"}
_REQUIRED_DEP_KINDS = frozenset({"req", "unordered"})


@dataclass
class _CatalogState:
    readme_text: str
    readme_name: str
    errors: list[str] = field(default_factory=list)
    seen_ids: set[str] = field(default_factory=set)
    conflicts_by_id: dict[str, list[str]] = field(default_factory=dict)
    deps_by_id: dict[str, list[tuple[str, str]]] = field(default_factory=dict)


def _ok(label: str) -> None:
    print(f"  ok       {label}")


def _opt(label: str, note: str) -> None:
    print(f"  optional {label}: {note}")


def _missing(label: str, hint: str) -> None:
    print(f"  MISSING  {label}: {hint}")


def _validate_root(data: dict[str, object], errors: list[str]) -> list[object] | None:
    if data.get("schema") != 1:
        errors.append(f"catalog.toml root schema must be 1 (got {data.get('schema')!r})")
    if data.get("version") != 1:
        errors.append(f"catalog.toml root version must be 1 (got {data.get('version')!r})")
    packs = data.get("packs")
    if not isinstance(packs, list) or not packs:
        errors.append("catalog.toml must define a non-empty [[packs]] list")
        return None
    return packs


def _parse_dependency(entry: object) -> tuple[str, str] | None:
    if not isinstance(entry, str):
        return None
    match = DEP_RE.match(entry.strip())
    if match is None:
        return None
    kind = _PREFIX_KIND[match.group("prefix") or ""]
    return kind, match.group("id")


def _validate_pack_identity(
    pack: dict[str, object],
    idx: int,
    state: _CatalogState,
) -> tuple[str, str] | None:
    pack_id = pack.get("id")
    label = f"packs[{idx}] ({pack_id!r})"
    for key in BASE_PACK_KEYS:
        if key not in pack:
            state.errors.append(f"{label}: missing required key '{key}'")
    if not isinstance(pack_id, str) or not pack_id:
        state.errors.append(f"{label}: id must be a non-empty string")
        return None
    if not TAG_RE.match(pack_id):
        state.errors.append(f"{label}: id must be a lowercase slug")
    if pack_id in RETIRED_PACK_IDS:
        state.errors.append(f"{label}: retired '{pack_id}' pack must not appear in catalog.toml")
    if pack_id in state.seen_ids:
        state.errors.append(f"{label}: duplicate pack id '{pack_id}'")
    state.seen_ids.add(pack_id)

    category = pack.get("category")
    if not isinstance(category, str) or not TAG_RE.match(category):
        state.errors.append(f"{label}: category must be a non-empty lowercase slug")
    return pack_id, label


def _validate_pack_metadata(pack: dict[str, object], label: str, errors: list[str]) -> bool:
    for field_name in ("name", "description"):
        val = pack.get(field_name)
        if not isinstance(val, str) or not val.strip():
            errors.append(f"{label}: {field_name} must be a non-empty string")
    version = pack.get("version")
    if not isinstance(version, str) or not SEMVER_RE.match(version):
        errors.append(f"{label}: version must be valid SemVer (got {version!r})")
    if pack.get("schema") != 1:
        errors.append(f"{label}: schema must be 1 (got {pack.get('schema')!r})")
    if not isinstance(pack.get("default_enabled"), bool):
        errors.append(f"{label}: default_enabled must be a boolean")
    if "restart_required" in pack and not isinstance(pack["restart_required"], bool):
        errors.append(f"{label}: restart_required must be a boolean")
    if pack.get("category") == "movie" and pack.get("restart_required") is not True:
        errors.append(f"{label}: movie packs must set restart_required = true")
    meta_pack = pack.get("meta_pack", False)
    if not isinstance(meta_pack, bool):
        errors.append(f"{label}: meta_pack must be a boolean")
        return False
    return meta_pack


def _validate_artifact_url(
    pack: dict[str, object], label: str, pack_id: str, errors: list[str]
) -> str | None:
    url = pack.get("url")
    if not isinstance(url, str) or not url.startswith(RELEASE_PREFIX):
        errors.append(f"{label}: url must start with {RELEASE_PREFIX}")
        return None
    if PLACEHOLDER_RE.search(url):
        errors.append(f"{label}: url contains placeholder text: {url}")
        return None
    expected = tuple(f"/{pack_id}{ext}" for ext in SUPPORTED_EXTENSIONS)
    if not url.endswith(expected):
        errors.append(f"{label}: url must end with one of {', '.join(expected)} (got {url})")
        return None
    return url.rsplit("/", 1)[-1]


def _validate_pack_artifact(
    pack: dict[str, object],
    label: str,
    meta_pack: bool,
    state: _CatalogState,
) -> None:
    pack_id = str(pack["id"])
    present = [key for key in ARTIFACT_PACK_KEYS if key in pack]
    if meta_pack and not present:
        if state.readme_text and f"`{pack_id}`" not in state.readme_text:
            state.errors.append(f"{label}: `{pack_id}` is not listed in {state.readme_name}")
        return
    for key in ARTIFACT_PACK_KEYS:
        if key not in pack:
            state.errors.append(f"{label}: missing required key '{key}'")

    filename = _validate_artifact_url(pack, label, pack_id, state.errors)
    sha = pack.get("sha256")
    if not isinstance(sha, str) or not SHA256_RE.match(sha):
        state.errors.append(f"{label}: sha256 must be 64 lowercase hex chars")
    size = pack.get("bytes")
    if isinstance(size, bool) or not isinstance(size, int) or size <= 0:
        state.errors.append(f"{label}: bytes must be a positive integer (got {size!r})")
    if state.readme_text and filename and f"`{filename}`" not in state.readme_text:
        state.errors.append(f"{label}: `{filename}` is not listed in {state.readme_name}")


def _validate_pack_tags(pack: dict[str, object], label: str, errors: list[str]) -> None:
    tags = pack.get("tags")
    if (
        not isinstance(tags, list)
        or not tags
        or any(not isinstance(tag, str) or not TAG_RE.match(tag) for tag in tags)
        or len(set(tags)) != len(tags)
    ):
        errors.append(f"{label}: tags must be a non-empty list of unique lowercase slugs")


def _validate_pack_conflicts(
    pack: dict[str, object],
    label: str,
    pack_id: str,
    state: _CatalogState,
) -> set[str]:
    conflicts = pack.get("conflicts", [])
    if (
        not isinstance(conflicts, list)
        or any(not isinstance(item, str) or not item for item in conflicts)
        or len(set(conflicts)) != len(conflicts)
        or pack_id in conflicts
    ):
        state.errors.append(f"{label}: conflicts must be a list of other pack ids")
        return set()
    state.conflicts_by_id[pack_id] = conflicts
    return set(conflicts)


def _validate_pack_dependencies(
    pack: dict[str, object],
    label: str,
    meta_pack: bool,
    conflict_set: set[str],
    state: _CatalogState,
) -> None:
    pack_id = str(pack["id"])
    raw_deps = pack.get("dependencies", [])
    if not isinstance(raw_deps, list):
        state.errors.append(f"{label}: dependencies must be a list of dependency specs")
        return
    parsed_list: list[tuple[str, str]] = []
    seen_targets: set[str] = set()
    for item in raw_deps:
        parsed = _parse_dependency(item)
        if parsed is None:
            state.errors.append(f"{label}: invalid dependency spec {item!r}")
            continue
        kind, target = parsed
        if target == pack_id:
            state.errors.append(f"{label}: dependency cannot reference itself ({target!r})")
        elif target in seen_targets:
            state.errors.append(f"{label}: duplicate dependency target '{target}'")
        elif kind != "conflict" and target in conflict_set:
            state.errors.append(f"{label}: dependency '{target}' contradicts conflicts list")
        seen_targets.add(target)
        parsed_list.append((kind, target))
    if meta_pack and not any(kind != "conflict" for kind, _ in parsed_list):
        state.errors.append(
            f"{label}: meta_pack must declare at least one required or optional dependency"
        )
    state.deps_by_id[pack_id] = parsed_list


def _validate_conflict_symmetry(state: _CatalogState) -> None:
    for pack_id, conflicts in state.conflicts_by_id.items():
        for other in conflicts:
            if other not in state.seen_ids:
                state.errors.append(f"{pack_id}: conflict references unknown pack '{other}'")
            elif pack_id not in state.conflicts_by_id.get(other, ()):
                state.errors.append(
                    f"{pack_id}: conflict with '{other}' must be declared on both packs"
                )


def _find_cycle(graph: dict[str, list[str]]) -> list[str] | None:
    color: dict[str, int] = {}
    stack: list[str] = []

    def dfs(node: str) -> list[str] | None:
        color[node] = 1
        stack.append(node)
        for dep in graph.get(node, ()):
            if color.get(dep, 0) == 1:
                return [*stack[stack.index(dep) :], dep]
            if color.get(dep, 0) == 0:
                found = dfs(dep)
                if found is not None:
                    return found
        stack.pop()
        color[node] = 2
        return None

    for start in sorted(graph):
        if color.get(start, 0) == 0:
            found = dfs(start)
            if found is not None:
                return found
    return None


def _validate_dependency_graph(state: _CatalogState) -> None:
    req_graph: dict[str, list[str]] = {}
    for pack_id, deps in state.deps_by_id.items():
        req_targets: list[str] = []
        for kind, target in deps:
            if kind in _REQUIRED_DEP_KINDS:
                if target not in state.seen_ids:
                    state.errors.append(
                        f"{pack_id}: required dependency references unknown pack '{target}'"
                    )
                else:
                    req_targets.append(target)
        req_graph[pack_id] = req_targets
    cycle = _find_cycle(req_graph)
    if cycle is not None:
        state.errors.append(f"dependency cycle detected: {' -> '.join(cycle)}")


def validate_catalog(catalog_path: Path, readme_path: Path) -> list[str]:
    """Validate catalog.toml schema, composable dependencies, meta-packs, and README listing."""
    if not catalog_path.is_file():
        return [f"Missing catalog file: {catalog_path}"]
    try:
        data = tomllib.loads(catalog_path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        return [f"Failed to parse {catalog_path}: {exc}"]

    errors: list[str] = []
    packs = _validate_root(data, errors)
    if packs is None:
        return errors

    readme_text = readme_path.read_text(encoding="utf-8") if readme_path.is_file() else ""
    state = _CatalogState(readme_text=readme_text, readme_name=readme_path.name, errors=errors)
    for idx, pack in enumerate(packs):
        if not isinstance(pack, dict):
            state.errors.append(f"packs[{idx}] must be a table")
            continue
        identity = _validate_pack_identity(pack, idx, state)
        if identity is None:
            continue
        pack_id, label = identity
        meta_pack = _validate_pack_metadata(pack, label, state.errors)
        _validate_pack_artifact(pack, label, meta_pack, state)
        _validate_pack_tags(pack, label, state.errors)
        conflict_set = _validate_pack_conflicts(pack, label, pack_id, state)
        _validate_pack_dependencies(pack, label, meta_pack, conflict_set, state)

    _validate_conflict_symmetry(state)
    _validate_dependency_graph(state)
    return state.errors


def run_doctor(root: Path, catalog_path: Path, readme_path: Path) -> int:
    """Check Python runtime, tools, required repo files, and catalog validity."""
    failed = False
    print("Host:")
    py_ver = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    _ok(f"python {py_ver} ({sys.executable})")

    git_path = shutil.which("git")
    if git_path:
        _ok(f"git ({git_path})")
    else:
        _missing("git", "install git with your package manager")
        failed = True

    print("Optional tools:")
    for tool, hint in (
        ("kacl-cli", "validates CHANGELOG.md (make falls back to uvx when available)"),
        ("mdformat", "formats Markdown (make falls back to uvx when available)"),
        (
            "ruff",
            "lints and formats Python tools and tests (make falls back to uvx when available)",
        ),
        ("git-cliff", "generates release notes from commits"),
        ("gh", "manages GitHub releases and PRs"),
    ):
        found = shutil.which(tool)
        if found:
            _ok(f"{tool} ({found})")
        else:
            _opt(tool, hint)

    print("Repository files:")
    for rel in REQUIRED_FILES:
        if (root / rel).is_file():
            _ok(rel)
        else:
            _missing(rel, "required repository file is missing")
            failed = True

    print("Catalog:")
    errors = validate_catalog(catalog_path, readme_path)
    if errors:
        for err in errors:
            _missing("catalog", err)
        failed = True
    else:
        _ok(f"{catalog_path.name} matches schema 1 and {readme_path.name}")

    return 1 if failed else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--doctor", action="store_true", help="Run host and repo prerequisite checks."
    )
    parser.add_argument(
        "--validate", action="store_true", help="Validate catalog.toml and README.md."
    )
    parser.add_argument(
        "--catalog",
        type=Path,
        default=ROOT / "catalog.toml",
        help="Path to catalog.toml.",
    )
    parser.add_argument(
        "--readme", type=Path, default=ROOT / "README.md", help="Path to README.md."
    )
    args = parser.parse_args()

    if not args.doctor and not args.validate:
        args.doctor = True

    if args.doctor:
        return run_doctor(ROOT, args.catalog, args.readme)

    errors = validate_catalog(args.catalog, args.readme)
    if errors:
        for err in errors:
            print(f"error: {err}", file=sys.stderr)
        return 1
    print(f"ok: {args.catalog.name} is valid and matches {args.readme.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
