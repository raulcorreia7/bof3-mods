"""Unit tests for bof3-mods catalog validation in tools/doctor.py."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parent.parent


def _load_doctor() -> ModuleType:
    path = ROOT / "tools" / "doctor.py"
    spec = importlib.util.spec_from_file_location("doctor", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


DOCTOR = _load_doctor()


def _pack_toml(pack_id: str = "sample", ext: str = ".zip", **fields: object) -> str:
    values: dict[str, object] = {
        "name": "Sample Pack",
        "description": "Sample description.",
        "version": "1.0.0",
        "category": "sample",
        "schema": 1,
        "default_enabled": True,
        "tags": ["ui"],
        "conflicts": [],
        "url": f"{DOCTOR.RELEASE_PREFIX}v1.0.0/{pack_id}{ext}",
        "sha256": "a" * 64,
        "bytes": 128,
    }
    values.update(fields)
    lines = ["[[packs]]", f'id = "{pack_id}"']
    for key, val in values.items():
        if isinstance(val, bool):
            encoded = "true" if val else "false"
        elif isinstance(val, int):
            encoded = str(val)
        elif isinstance(val, list):
            encoded = "[" + ", ".join(f'"{item}"' for item in val) + "]"
        else:
            encoded = f'"{val}"'
        lines.append(f"{key} = {encoded}")
    return "\n".join(lines) + "\n"


def _validate(catalog_body: str, readme_body: str) -> list[str]:
    with tempfile.TemporaryDirectory() as tmp:
        cat = Path(tmp) / "catalog.toml"
        readme = Path(tmp) / "README.md"
        cat.write_text(catalog_body, encoding="utf-8")
        readme.write_text(readme_body, encoding="utf-8")
        return DOCTOR.validate_catalog(cat, readme)


class DoctorValidationTests(unittest.TestCase):
    def _assert_error_substrings(self, packs: list[str], readme: str, expected: list[str]) -> None:
        body = "schema = 1\nversion = 1\n\n" + "\n".join(packs)
        errors = _validate(body, readme)
        for needle in expected:
            matching = [err for err in errors if needle in err]
            self.assertGreaterEqual(len(matching), 1, f"missing {needle!r} in {errors}")

    def test_live_catalog_is_valid(self) -> None:
        errors = DOCTOR.validate_catalog(ROOT / "catalog.toml", ROOT / "README.md")
        self.assertEqual(errors, [])

    def test_accepts_zip_and_legacy_pk4_artifacts(self) -> None:
        body = (
            "schema = 1\nversion = 1\n\n"
            + _pack_toml("hud", ".zip", category="ui")
            + "\n"
            + _pack_toml("lang", ".pk4", category="language")
        )
        self.assertEqual(_validate(body, "`hud.zip` and `lang.pk4`\n"), [])

    def test_rejects_bad_extensions_and_readme_mismatches(self) -> None:
        cases = [
            ("hud", ".zip", "Only `hud.pk4` listed.\n", "`hud.zip`"),
            ("hud", ".tar.gz", "`hud.tar.gz`\n", "must end with one of"),
        ]
        for pack_id, ext, readme, expected in cases:
            with self.subTest(ext=ext):
                self._assert_error_substrings([_pack_toml(pack_id, ext)], readme, [expected])

    def test_validates_metadata_and_artifact_invariants(self) -> None:
        self._assert_error_substrings(
            [_pack_toml("intro", name="  ", description="", version="v1.0", category="movie")],
            "`intro.zip`\n",
            [
                "name must be a non-empty string",
                "description must be a non-empty string",
                "valid SemVer",
                "restart_required = true",
            ],
        )
        self._assert_error_substrings(
            [
                _pack_toml("themes", category="ui", sha256="BAD", bytes=0),
                _pack_toml("other", category="ui"),
            ],
            "`themes.zip` `other.zip`\n",
            ["retired 'themes'", "already owned", "sha256", "bytes"],
        )

    def test_enforces_symmetric_conflicts(self) -> None:
        self._assert_error_substrings(
            [
                _pack_toml("alpha", category="a", conflicts=["beta"]),
                _pack_toml("beta", category="b", conflicts=[]),
            ],
            "`alpha.zip` `beta.zip`\n",
            ["declared on both packs"],
        )


if __name__ == "__main__":
    unittest.main()
