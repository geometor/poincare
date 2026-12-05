"""Source-first assembly, folio-layer audit, and cold-rebuild parity tests for *Science and Hypothesis*."""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

from geometor.poincare.assemble import (
    EDITION_SLUG,
    assemble_all,
    assemble_edition,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
ED_DIR = REPO_ROOT / "resources" / EDITION_SLUG
DOC_BOOK = REPO_ROOT / "docsrc" / EDITION_SLUG


def _assembled_tree_bytes(root: Path) -> dict[str, bytes]:
    """Return ``{rel_posix: bytes}`` for all assembled files under ``root`` (excluding static ``people/``)."""
    out: dict[str, bytes] = {}
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        if rel.startswith("people/"):
            continue
        out[rel] = p.read_bytes()
    return out


def test_folio_layer_completeness_and_manifest_integrity() -> None:
    """All 294 archival scans have .rst, .notes.rst, .json, and clean manifest/maps."""
    folios_dir = ED_DIR / "folios"
    manifest = json.loads((ED_DIR / "pdf_manifest.json").read_text(encoding="utf-8"))
    smap = json.loads((ED_DIR / "structure_map.json").read_text(encoding="utf-8"))
    fmap = json.loads((ED_DIR / "folio_map.json").read_text(encoding="utf-8"))

    disk_scans = sorted(p.stem for p in folios_dir.glob("[0-9][0-9][0-9][0-9].png"))
    assert len(disk_scans) == 294
    assert manifest["total_scans"] == 294
    assert len(manifest.get("skipped_leaves") or []) == 4
    assert all(s.get("bytes", 0) > 0 and "error" not in s for s in manifest["scans"])
    assert set(smap["folios"].keys()) == set(disk_scans)
    assert set(fmap["folios"].keys()) == set(disk_scans)

    for fid in disk_scans:
        assert (folios_dir / f"{fid}.rst").is_file(), f"Missing {fid}.rst"
        assert (folios_dir / f"{fid}.notes.rst").is_file(), f"Missing {fid}.notes.rst"
        jpath = folios_dir / f"{fid}.json"
        assert jpath.is_file(), f"Missing {fid}.json"
        jdata = json.loads(jpath.read_text(encoding="utf-8"))
        assert jdata["folio"] == fid
        assert jdata["leaf"] == int(fid) - 1
        assert isinstance(jdata.get("graphics"), list)


def test_assemble_check_clean_and_zero_inline_folios() -> None:
    """Running assemble_edition in check mode reports zero diffs, audit_ok=True, and footer-only folios."""
    res = assemble_edition(REPO_ROOT, check=True)
    assert res["ok"] is True
    assert res["audit_ok"] is True
    assert res["diffs"] == []
    assert res["collections_count"] == 5
    assert res["units_count"] == 14
    assert res["audit"]["total_scans"] == 294
    assert res["audit"]["unmapped_scans"] == []
    assert res["audit"]["missing_rst"] == []
    assert res["audit"]["stub_rst"] == []
    assert res["audit"]["missing_notes"] == []
    assert res["audit"]["missing_crops"] == []
    assert res["audit"]["missing_svgs"] == []

    # Verify assemble_all alias matches identically
    res_all = assemble_all(REPO_ROOT, check=True)
    assert res_all["ok"] is True
    assert res_all["diffs"] == []

    # Verify zero inline `.. folio::` prose breaks in docsrc/science_and_hypothesis/
    for rst_file in sorted(DOC_BOOK.rglob("*.rst")):
        txt = rst_file.read_text(encoding="utf-8")
        assert not re.search(r"^\s*\.\.\s+folio::", txt, flags=re.MULTILINE), (
            f"Unexpected inline .. folio:: directive in {rst_file}"
        )


def test_cold_rebuild_byte_for_byte_parity(tmp_path: Path) -> None:
    """Cold-assembling into an empty tmp_path produces byte-for-byte identical docsrc/science_and_hypothesis/."""
    dst_ed = tmp_path / "resources" / EDITION_SLUG
    shutil.copytree(ED_DIR, dst_ed)
    (tmp_path / "docsrc").mkdir(parents=True, exist_ok=True)

    res = assemble_edition(tmp_path, write=True)
    assert res["ok"] is True
    assert res["audit_ok"] is True
    assert res["units_count"] == 14

    # Re-check inside tmp_path must report zero diffs
    chk = assemble_edition(tmp_path, check=True)
    assert chk["ok"] is True
    assert chk["diffs"] == []

    expected = _assembled_tree_bytes(DOC_BOOK)
    actual = _assembled_tree_bytes(tmp_path / "docsrc" / EDITION_SLUG)
    assert set(actual.keys()) == set(expected.keys()), (
        f"File tree mismatch: extra={sorted(set(actual) - set(expected))}, "
        f"missing={sorted(set(expected) - set(actual))}"
    )
    for rel_path, exp_bytes in expected.items():
        assert actual[rel_path] == exp_bytes, f"Byte mismatch on cold rebuild: {rel_path}"
