"""Deterministic source-first Book Codex assembler for Poincaré's *Science and Hypothesis* (1902 / 1905).

Assembles 100% of ``docsrc/science_and_hypothesis/`` directly from
``resources/science_and_hypothesis/`` on every ``publish assemble`` invocation:

- Book Root and 4 Part ``.. collection::`` container pages compiled declaratively from
  ``structure_map.json["collections"]`` via ``sync_collection_containers``
- French title page compiled from ``fr/title-fr.rst``
- Book Root and 4 Part container summaries compiled from ``summaries/``
- All 14 canonical treatise leaf units (Prefaces + Chapters I–XIII across Parts I–IV):

  - ``index.rst`` (de-paginated verbatim 1905 London Walter Scott / Greenstreet prose compiled
    directly from ``folios/<NNNN>.rst`` across all 262 printed content pages [pp. ix, xi–xxvii,
    1–244], with seamless cross-folio hyphen & sentence healing, unified Translation Dictionary
    table across pp. 41–42, balanced unit footnotes, 8 interactive ``.euclid-graphic`` SVG figures,
    and Flammarion 1902 critical restorations)
  - ``fr.rst`` (synchronized 1902 Flammarion French witness track compiled from ``fr/`` with
    matching ``:folios:`` badges on all 9 bilingual units: Prefaces, Chs. I–VII, Ch. IX)
  - ``summary.rst`` (analytical summary compiled from ``summaries/``)
  - ``notes.rst`` (editorial commentary from ``notes/`` plus deterministic **Archival Folio
    Provenance** table linking every folio to Internet Archive ``scienceandhypoth00poinuoft``
    and GitHub witness files)
- Scholarly apparatus pages ``concordance.rst`` and ``glossary.rst`` compiled from JSON registries

Usage::

    python -m geometor.poincare.assemble --check
    python -m geometor.poincare.assemble
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        audit_edition_structure,
        emit_repo_stats_rst,
        sync_collection_containers,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        audit_edition_structure,
        emit_repo_stats_rst,
        sync_collection_containers,
    )

EDITION_SLUG = "science_and_hypothesis"
BOOK_DOCSRC = "science_and_hypothesis"
GITHUB_BLOB_BASE = (
    "https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios"
)
IA_BASE_URL = "https://archive.org/details/scienceandhypoth00poinuoft"

_FOLIO_META_LINE_RE = re.compile(
    r"^:(?:folio|page|section|language|book|title|unit|kind|status|signature):(?:\s|$)"
)
_SOURCE_META_LINE_RE = re.compile(r"^:([a-zA-Z0-9_-]+):(?!`)\s*(.*)$")
_DIRECTIVE_START_RE = re.compile(r"^\.\.\s+[a-zA-Z0-9_-]+::")
_FOOTNOTE_DEF_RE = re.compile(r"^\.\.\s+\[#([A-Za-z0-9_]+)\]")
_FOOTNOTE_REF_RE = re.compile(r"\[#([A-Za-z0-9_]+)\]_")
_INLINE_FOLIO_DIRECTIVE_RE = re.compile(r"^\.\.\s+folio::\b")
_ANCHOR_LINE_RE = re.compile(r"^\.\.\s+_([^:]+):\s*$")
_HEADING_UNDERLINE_RE = re.compile(r"^[=\-~^\"+#*`]{3,}$")
_TRANSITION_RE = re.compile(r"^-{4,}$")
_HYPHEN_END_RE = re.compile(r"([A-Za-z\u00C0-\u024F])-\s*$")
_TERMINAL_PUNCT_RE = re.compile(r"[.?!:]$")
_TRAILING_CLOSERS_RE = re.compile(r"(\s*\[#[A-Za-z0-9_]+\]_|\*|\)|\]|\"|\u201d|')+\s*$")
_LIST_ITEM_RE = re.compile(r"^(?:[-*+]|\d+[.)])\s+")
_DROP_CHAPTER_RUBRIC_RE = re.compile(
    r"^\.\.\s+rubric::\s*(?:"
    r"SCIENCE AND HYPOTHESIS\.|"
    r"PART\s+[IVX]+\.|"
    r"NUMBER AND MAGNITUDE\.|"
    r"SPACE\.|"
    r"FORCE\.|"
    r"NATURE\.|"
    r"CHAPTER\s+[IVX]+\.(?:\s*\[#[A-Za-z0-9_]+\]_)?|"
    r"ON THE NATURE OF MATHEMATICAL REASONING\.|"
    r"MATHEMATICAL MAGNITUDE AND EXPERIMENT\.|"
    r"NON-EUCLIDEAN GEOMETRIES\.|"
    r"SPACE AND GEOMETRY\.|"
    r"EXPERIMENT AND GEOMETRY\.|"
    r"THE CLASSICAL MECHANICS\.|"
    r"RELATIVE AND ABSOLUTE MOTION\.|"
    r"ENERGY AND THERMO-DYNAMICS\.|"
    r"HYPOTHESES IN PHYSICS\.|"
    r"THE THEORIES OF MODERN PHYSICS\.|"
    r"THE CALCULUS OF PROBABILITIES\.|"
    r"OPTICS AND ELECTRICITY\.|"
    r"ELECTRO-DYNAMICS\."
    r")\s*$",
    re.IGNORECASE,
)

__all__ = [
    "BOOK_DOCSRC",
    "EDITION_SLUG",
    "assemble_all",
    "assemble_edition",
    "compile_unit_en_body",
    "default_repo_root",
    "main",
]


def default_repo_root() -> Path:
    """Return the root directory of the ``geometor/poincare`` repository."""
    return Path(__file__).resolve().parents[3]


def _write_if_changed(path: Path, content: str, *, write: bool) -> bool:
    """Write ``content`` to ``path`` when changed and ``write`` is True; return whether it differed."""
    existing = path.read_text(encoding="utf-8") if path.is_file() else None
    changed = existing != content
    if write and changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return changed


def _rst_heading(title: str, char: str) -> str:
    """Format an RST section heading underlined with ``char``."""
    clean = " ".join(title.splitlines()).strip()
    return f"{clean}\n{char * max(len(clean), 4)}"


def _format_frontmatter(fields: list[tuple[str, str]]) -> str:
    """Format ordered ``(key, value)`` frontmatter pairs omitting empty values."""
    return "\n".join(f":{k}: {v}" for k, v in fields if v)


def _split_source_meta_and_body(text: str) -> tuple[dict[str, str], str]:
    """Split leading RST frontmatter field lines from body text."""
    lines = text.splitlines()
    meta: dict[str, str] = {}
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            if meta:
                break
            continue
        m = _SOURCE_META_LINE_RE.match(s)
        if m:
            meta[m.group(1).strip()] = m.group(2).strip()
            i += 1
            continue
        break
    while i < len(lines) and not lines[i].strip():
        i += 1
    return meta, "\n".join(lines[i:]).strip()


def _extract_leading_anchors(body: str) -> tuple[list[str], str]:
    """Extract leading ``.. _anchor:`` lines from ``body``."""
    lines = body.splitlines()
    anchors: list[str] = []
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        m = _ANCHOR_LINE_RE.match(s)
        if m:
            anchors.append(m.group(1).strip())
            i += 1
            continue
        break
    return anchors, "\n".join(lines[i:]).strip()


def _dedupe_anchors(anchors: list[str]) -> list[str]:
    """Deduplicate Sphinx anchor names case-insensitively preserving order."""
    out: list[str] = []
    seen: set[str] = set()
    for anc in anchors:
        clean = anc.strip().lstrip("_").rstrip(":")
        key = clean.lower()
        if clean and key not in seen:
            seen.add(key)
            out.append(clean)
    return out


def _strip_inline_folio_directives(body: str) -> str:
    """Remove any legacy inline ``.. folio::`` directives from ``body``."""
    lines = body.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)
    while i < n:
        if _INLINE_FOLIO_DIRECTIVE_RE.match(lines[i].strip()):
            i += 1
            while i < n:
                nxt = lines[i]
                if not nxt.strip():
                    i += 1
                    break
                if nxt.startswith((" ", "\t")):
                    i += 1
                    continue
                break
            continue
        out.append(lines[i])
        i += 1
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()


def _split_rst_blocks(lines: list[str]) -> list[str]:
    """Split RST lines into indentation-aware blocks preserving multi-line directives & footnotes."""
    blocks: list[str] = []
    n = len(lines)
    i = 0
    while i < n:
        while i < n and not lines[i].strip():
            i += 1
        if i >= n:
            break
        first = lines[i]
        if _DIRECTIVE_START_RE.match(first) or _FOOTNOTE_DEF_RE.match(first):
            start = i
            i += 1
            while i < n:
                if lines[i].strip() and not lines[i].startswith((" ", "\t")):
                    break
                i += 1
            blocks.append("\n".join(lines[start:i]).rstrip())
        else:
            start = i
            i += 1
            while i < n and lines[i].strip():
                if _DIRECTIVE_START_RE.match(lines[i]) or _FOOTNOTE_DEF_RE.match(lines[i]):
                    break
                i += 1
            blocks.append("\n".join(lines[start:i]).rstrip())
    return blocks


def _parse_folio_file(folio_path: Path) -> tuple[dict[str, str], list[str], list[str]]:
    """Parse ``<NNNN>.rst`` into ``(meta, body_blocks, footnote_blocks)``."""
    raw = folio_path.read_text(encoding="utf-8")
    lines = raw.splitlines()
    meta: dict[str, str] = {}
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            if meta:
                break
            continue
        if _FOLIO_META_LINE_RE.match(s):
            k, v = s[1:].split(":", 1)
            meta[k.strip()] = v.strip()
            i += 1
            continue
        break
    while i < len(lines) and not lines[i].strip():
        i += 1

    rest_lines = lines[i:]
    # Treat `----` as the footnote divider ONLY when followed by `.. [#...]` footnote definitions
    fn_split_idx: int | None = None
    for idx_l, ln in enumerate(rest_lines):
        if _TRANSITION_RE.match(ln.strip()):
            tail_nonempty = [t.strip() for t in rest_lines[idx_l + 1 :] if t.strip()]
            if tail_nonempty and _FOOTNOTE_DEF_RE.match(tail_nonempty[0]):
                fn_split_idx = idx_l
                break

    if fn_split_idx is not None:
        body_lines = rest_lines[:fn_split_idx]
        fn_lines = rest_lines[fn_split_idx + 1 :]
    else:
        body_lines = rest_lines
        fn_lines = []

    return meta, _split_rst_blocks(body_lines), _split_rst_blocks(fn_lines)


def _is_heading_block(block: str) -> bool:
    """Return True if ``block`` is an underlined RST heading."""
    ls = [ln.rstrip() for ln in block.strip().splitlines() if ln.strip()]
    if len(ls) == 2 and _HEADING_UNDERLINE_RE.match(ls[1].strip()):
        return True
    return bool(
        len(ls) == 3
        and _HEADING_UNDERLINE_RE.match(ls[0].strip())
        and _HEADING_UNDERLINE_RE.match(ls[2].strip())
    )


def _is_structural_block(block: str) -> bool:
    """Return True if ``block`` should not be merged across a folio boundary."""
    s = block.strip()
    if not s or _is_heading_block(s):
        return True
    if _TRANSITION_RE.match(s) or s == "* * *":
        return True
    first_raw = block.splitlines()[0]
    if first_raw.startswith("   "):
        return True
    first = s.splitlines()[0].lstrip()
    if _DIRECTIVE_START_RE.match(first) or first.startswith(("| ", "+-", ".. _", ".. [")):
        return True
    if re.match(r"^(?:\\?\([0-9]+\)|[0-9]+\\?\.|[IVX]+\\?\.)\s+", first):
        return True
    if re.match(r"^(?:W\\\. J\. G\.|J\\\. LARMOR\.|\*February\* 1905\.)", first):
        return True
    return bool(_LIST_ITEM_RE.match(first))


def _join_prose(prev: str, nxt: str) -> str:
    """Join continuation prose across a folio boundary, healing hyphenated and split-italic breaks."""
    p = prev.rstrip()
    n = nxt.strip()
    if p.endswith("*") and not p.endswith("**") and n.startswith("*") and not n.startswith("**"):
        return p[:-1] + " " + n[1:]
    if _HYPHEN_END_RE.search(p):
        return _HYPHEN_END_RE.sub(r"\1", p) + n
    return p + " " + n


def _should_merge_prose(prev: str, nxt: str) -> bool:
    """Return True when ``nxt`` continues the trailing paragraph ``prev`` across a page break."""
    if _is_structural_block(prev) or _is_structural_block(nxt):
        return False
    if _HYPHEN_END_RE.search(prev):
        return True
    tail = _TRAILING_CLOSERS_RE.sub("", prev.strip())
    return bool(tail and not _TERMINAL_PUNCT_RE.search(tail))


def _merge_split_dictionary_tables(blocks: list[str]) -> list[str]:
    """Merge Poincaré's split Translation Dictionary list-tables across pp. 41–42 into one table."""
    merged: list[str] = []
    i = 0
    while i < len(blocks):
        cur = blocks[i]
        if (
            cur.startswith(".. list-table::")
            and "*Space*" in cur
            and i + 1 < len(blocks)
            and blocks[i + 1].startswith(".. list-table::")
            and "*Plane*" in blocks[i + 1]
        ):
            # Extract bullet rows from both list-tables
            rows_a = [ln for ln in cur.splitlines() if ln.startswith("   * ") or ln.startswith("     ")]
            rows_b = [ln for ln in blocks[i + 1].splitlines() if ln.startswith("   * ") or ln.startswith("     ")]
            combined = [
                ".. list-table:: Poincaré's Non-Euclidean Translation Dictionary (*EN pp. 41–42*)",
                "   :header-rows: 1",
                "   :widths: 32 68",
                "",
                "   * - Lobachevskian Term",
                "     - Ordinary Euclidean Translation",
                *rows_a,
                *rows_b,
            ]
            merged.append("\n".join(combined))
            i += 2
            continue
        merged.append(cur)
        i += 1
    return merged


def _apply_unit_inserts(blocks: list[str], inserts: list[dict[str, Any]]) -> list[str]:
    """Insert declarative figure ``.. picture::`` blocks and critical restorations cleanly."""
    if not inserts:
        return blocks
    result = list(blocks)
    for ins in inserts:
        rst_snippet = str(ins.get("rst") or "").strip()
        if not rst_snippet:
            continue
        if ins.get("at_end"):
            result.append(rst_snippet)
            continue
        needle = str(ins.get("after_substring") or "")
        if not needle:
            continue
        placed = False
        for idx_b, blk in enumerate(result):
            if needle in blk:
                result.insert(idx_b + 1, rst_snippet)
                placed = True
                break
        if not placed:
            raise ValueError(f"Insert anchor substring not found in compiled unit blocks: {needle!r}")
    return result


def compile_unit_en_body(
    unit: dict[str, Any],
    folios_dir: Path,
) -> tuple[str, list[str]]:
    """Compile de-paginated verbatim 1905 English RST body for one unit from ``folios/<NNNN>.rst``.

    Args:
        unit: Unit specification dictionary from ``structure_map.json["units"]``.
        folios_dir: Directory containing ``<NNNN>.rst`` folio transcriptions.

    Returns:
        Tuple ``(body_rst, rubric_footnote_refs)`` where ``rubric_footnote_refs`` holds any
        footnote references originally attached to a dropped chapter-opener rubric (e.g. Ch. XII).
    """
    fids: list[str] = [str(f) for f in unit.get("folios") or []]
    assembled: list[str] = []
    fn_defs: dict[str, str] = {}
    rubric_fn_refs: list[str] = []

    for fid in fids:
        folio_path = folios_dir / f"{fid}.rst"
        _fmeta, body_blocks, fn_blocks = _parse_folio_file(folio_path)
        for fb in fn_blocks:
            m_fn = _FOOTNOTE_DEF_RE.match(fb.strip())
            if m_fn:
                fn_defs[m_fn.group(1)] = fb.strip()

        filtered: list[str] = []
        for blk in body_blocks:
            s = blk.strip()
            if _DROP_CHAPTER_RUBRIC_RE.match(s):
                # Preserve any footnote reference attached to the chapter heading (e.g., Ch. XII)
                for fn_ref in _FOOTNOTE_REF_RE.findall(s):
                    if fn_ref not in rubric_fn_refs:
                        rubric_fn_refs.append(fn_ref)
                continue
            filtered.append(blk)

        if not filtered:
            continue

        if assembled and _should_merge_prose(assembled[-1], filtered[0]):
            assembled[-1] = _join_prose(assembled[-1], filtered[0])
            filtered = filtered[1:]

        assembled.extend(filtered)

    assembled = _merge_split_dictionary_tables(assembled)
    assembled = _apply_unit_inserts(assembled, list(unit.get("inserts") or []))

    body_text = "\n\n".join(assembled).strip()

    # Collect and balance all footnotes referenced in this unit (including rubric footnotes)
    ref_order: list[str] = list(rubric_fn_refs)
    for fn_id in _FOOTNOTE_REF_RE.findall(body_text):
        if fn_id not in ref_order:
            ref_order.append(fn_id)

    if ref_order:
        fn_out = ["----", ".. rubric:: Footnotes"]
        for fn_id in ref_order:
            if fn_id in fn_defs:
                fn_out.append(fn_defs[fn_id])
        body_text = f"{body_text}\n\n" + "\n\n".join(fn_out)

    return body_text.strip(), rubric_fn_refs


def _render_provenance_table(
    folios: list[str],
    folio_map_entries: dict[str, Any],
) -> str:
    """Render deterministic Archival Folio Provenance table for ``notes.rst``."""
    lines = [
        "Archival Folio Provenance",
        "-------------------------",
        "",
        (
            "Primary scanned English witness: Henri Poincaré, *Science and Hypothesis*, translated by "
            "W. J. Greenstreet with a Preface by J. Larmor (London and Newcastle-on-Tyne: The Walter "
            "Scott Publishing Co., Ltd., 1905; University of Toronto Library copy, Internet Archive "
            f"`scienceandhypoth00poinuoft <{IA_BASE_URL}>`__)."
        ),
        "",
        ".. list-table::",
        "   :header-rows: 1",
        "   :widths: 12 12 22 54",
        "",
        "   * - Folio",
        "     - 1905 p.",
        "     - Internet Archive",
        "     - GitHub Witness Assets",
    ]
    for fid in folios:
        entry = folio_map_entries.get(fid) or {}
        page = str(entry.get("page") or "—")
        leaf = entry.get("leaf")
        ia_url = str(entry.get("url") or f"{IA_BASE_URL}/page/n{int(fid) - 1}/mode/1up")
        leaf_label = f"leaf n{leaf}" if leaf is not None else f"scan {fid}"
        png_url = f"{GITHUB_BLOB_BASE}/{fid}.png"
        rst_url = f"{GITHUB_BLOB_BASE}/{fid}.rst"
        notes_url = f"{GITHUB_BLOB_BASE}/{fid}.notes.rst"
        json_url = f"{GITHUB_BLOB_BASE}/{fid}.json"
        lines.extend(
            [
                f"   * - ``{fid}``",
                f"     - {page}",
                f"     - `{leaf_label} <{ia_url}>`__",
                (
                    f"     - `Scan (.png) <{png_url}>`__ · "
                    f"`Transcription (.rst) <{rst_url}>`__ · "
                    f"`Notes (.notes.rst) <{notes_url}>`__ · "
                    f"`Manifest (.json) <{json_url}>`__"
                ),
            ]
        )
    lines.append("")
    return "\n".join(lines)


def _render_summary_file(
    src_path: Path,
    *,
    folios_csv: str = "",
    folio_first: str = "",
    tracks: str = "",
    order: int | None = None,
    breadcrumb_title: str = "",
) -> str:
    """Compile a summary track from ``resources/science_and_hypothesis/summaries/``."""
    meta, raw_body = _split_source_meta_and_body(src_path.read_text(encoding="utf-8"))
    anchors, body = _extract_leading_anchors(raw_body)
    body = _strip_inline_folio_directives(body)

    fm_fields: list[tuple[str, str]] = [
        ("layout", meta.get("layout", "book")),
        ("type", meta.get("type", "summary")),
    ]
    if order is not None:
        fm_fields.append(("order", str(order)))
    for opt_k in ("canonical_id", "title"):
        if meta.get(opt_k):
            fm_fields.append((opt_k, meta[opt_k]))
    if breadcrumb_title:
        fm_fields.append(("breadcrumb_title", breadcrumb_title))
    if tracks:
        fm_fields.append(("tracks", tracks))
    if folio_first:
        fm_fields.append(("folio", folio_first))
    if folios_csv:
        fm_fields.append(("folios", folios_csv))
    if meta.get("excerpt"):
        fm_fields.append(("excerpt", meta["excerpt"]))

    parts = [_format_frontmatter(fm_fields)]
    if anchors:
        parts.append("\n".join(f".. _{a}:" for a in _dedupe_anchors(anchors)))
    parts.append(body)
    return "\n\n".join(p for p in parts if p).rstrip() + "\n"


def _render_notes_file(
    src_path: Path,
    *,
    unit: dict[str, Any],
    folios: list[str],
    folio_map_entries: dict[str, Any],
    tracks: str,
) -> str:
    """Compile a unit ``notes.rst`` combining editorial commentary and archival folio provenance."""
    meta, raw_body = _split_source_meta_and_body(src_path.read_text(encoding="utf-8"))
    anchors, body = _extract_leading_anchors(raw_body)
    body = _strip_inline_folio_directives(body)
    body = re.split(
        r"\n+(?:Archival Folio Provenance|Folio Audit Trail[^\n]*)\n-+",
        body,
    )[0].strip()

    canon_id = str(unit.get("canonical_id") or "")
    order_val = int(unit.get("order") or 0)
    title = f"{unit['title']} — Scholarly Notes"
    bcrumb = f"{unit.get('breadcrumb_title', canon_id)} Notes"

    fm_fields: list[tuple[str, str]] = [
        ("layout", meta.get("layout", "book")),
        ("type", meta.get("type", "notes")),
        ("canonical_id", canon_id),
        ("order", str(order_val)),
        ("title", title),
        ("breadcrumb_title", bcrumb),
        ("tracks", tracks),
    ]
    if folios:
        fm_fields.append(("folio", folios[0]))
        fm_fields.append(("folios", ", ".join(folios)))

    prov = _render_provenance_table(folios, folio_map_entries)
    parts = [_format_frontmatter(fm_fields)]
    if anchors:
        parts.append("\n".join(f".. _{a}:" for a in _dedupe_anchors(anchors)))
    parts.append(body)
    parts.append(prov.strip())
    return "\n\n".join(p for p in parts if p).rstrip() + "\n"


def _render_fr_file(
    src_path: Path,
    *,
    unit: dict[str, Any],
    folios: list[str],
    tracks: str,
) -> str:
    """Compile a unit ``fr.rst`` from ``resources/science_and_hypothesis/fr/`` with synced ``:folios:``."""
    raw_body = src_path.read_text(encoding="utf-8").strip()
    body = _strip_inline_folio_directives(raw_body)

    fr_title = str(unit.get("fr_title") or unit["title"])
    fr_canon = str(unit.get("fr_canonical_id") or unit.get("canonical_id") or "")
    fr_rubric = str(unit.get("fr_rubric") or "")
    order_val = int(unit.get("order") or 0)
    fr_anchors = _dedupe_anchors(list(unit.get("fr_anchors") or []))

    fm_fields: list[tuple[str, str]] = [
        ("layout", "book"),
        ("type", "fr"),
        ("canonical_id", fr_canon),
        ("order", str(order_val)),
        ("title", fr_title),
        ("breadcrumb_title", fr_canon),
        ("tracks", tracks),
    ]
    if folios:
        fm_fields.append(("folio", folios[0]))
        fm_fields.append(("folios", ", ".join(folios)))

    parts = [_format_frontmatter(fm_fields)]
    if fr_anchors:
        parts.append("\n".join(f".. _{a}:" for a in fr_anchors))
    parts.append(_rst_heading(fr_title, "="))
    if fr_rubric:
        parts.append(f".. rubric:: {fr_rubric}")
    parts.append(body)
    return "\n\n".join(p for p in parts if p).rstrip() + "\n"


def _render_apparatus_pages(ed_dir: Path, book_docsrc: Path, *, write: bool) -> list[str]:
    """Compile ``concordance.rst`` and ``glossary.rst`` deterministically from JSON registries."""
    changed: list[str] = []
    concordance = json.loads((ed_dir / "concordance.json").read_text(encoding="utf-8"))
    glossary: dict[str, dict[str, str]] = json.loads(
        (ed_dir / "glossary.json").read_text(encoding="utf-8")
    )

    conc_lines = [
        ":navigation: footer",
        ":order: 90",
        ":nav_title: Concordance",
        ":layout: book",
        "",
        ".. _concordance:",
        "",
        "Poincaré Translation Dictionary & Cross-Corpus Concordance",
        "==========================================================",
        "",
        ".. rubric:: Mapping *La Science et l'Hypothèse* (1902 / 1905) across the GEOMETOR Digital Scriptorium & Symbolic Engine",
        "",
        concordance["description"],
        "",
        "----",
        "",
        "I. Poincaré's Hyperbolic Translation Dictionary (*Ch. III, pp. 56–58*)",
        "----------------------------------------------------------------------",
        "",
        ".. list-table::",
        "   :header-rows: 1",
        "   :widths: 24 30 46",
        "",
        "   * - Lobachevskian Term",
        "     - Euclidean Disk Model Translation (:math:`\\mathbb{D} \\subset \\mathbb{R}^2`)",
        "     - Exact ``geometor.poincare`` Algebraic Realization",
    ]
    for row in concordance["dictionary_mappings"]:
        conc_lines.extend(
            [
                f"   * - **{row['hyperbolic_term']}** (*{row['french_term']}*)",
                f"     - {row['euclidean_translation']}",
                f"     - {row['symbolic_realization']}",
            ]
        )
    conc_lines.extend(
        [
            "",
            "----",
            "",
            "II. Cross-Repository Philosophical & Geometric Concordance",
            "----------------------------------------------------------",
            "",
        ]
    )
    for entry in concordance["entries"]:
        hdr = f"{entry['id']} — {entry['title']}"
        conc_lines.extend(
            [
                hdr,
                "~" * len(hdr),
                "",
                f"* **Locus in Poincaré:** {entry['poincare_locus']} (:ref:`{entry['unit_ref_label']} <{entry['unit_ref']}>`)",
                f"* **GEOMETOR Canon Links:** {', '.join(f'``geometor/{r}``' for r in entry['sister_repos'])}",
                f"* **Exact Symbolic Construction:** ``{entry['symbolic_function']}``",
                "",
                entry["synthesis"],
                "",
            ]
        )
    conc_text = "\n".join(conc_lines).rstrip() + "\n"
    if _write_if_changed(book_docsrc / "concordance.rst", conc_text, write=write):
        changed.append("concordance.rst")

    gloss_lines = [
        ":navigation: footer",
        ":order: 93",
        ":nav_title: Glossary",
        ":layout: book",
        "",
        ".. _glossary:",
        "",
        "========",
        "Glossary",
        "========",
        "",
        ".. rubric:: French (1902), German, Latin, and English Terminology of Conventionalism & Non-Euclidean Geometry",
        "",
    ]
    for key, g in glossary.items():
        hdr = f"{g['headword']} — *{g['translation']}* ``[{g['language']}]``"
        gloss_lines.extend(
            [
                f".. _term-{key}:",
                "",
                hdr,
                "-" * len(hdr),
                "",
                g["definition"],
                "",
            ]
        )
    gloss_text = "\n".join(gloss_lines).rstrip() + "\n"
    if _write_if_changed(book_docsrc / "glossary.rst", gloss_text, write=write):
        changed.append("glossary.rst")

    return changed


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
    check: bool = False,
) -> dict[str, Any]:
    """Assemble ``docsrc/science_and_hypothesis/`` deterministically from archival folios.

    Args:
        repo_root: Optional repository root path (defaults to auto-detected repo root).
        write: When True (and ``check`` is False), write updated RST files to disk.
        check: When True, perform a dry-run audit and report any diffs without writing files.

    Returns:
        Structured JSON-safe assembly report dictionary.
    """
    do_write = bool(write) and not bool(check)
    root = Path(repo_root).expanduser().resolve() if repo_root else default_repo_root()
    ed_dir = root / "resources" / EDITION_SLUG
    folios_dir = ed_dir / "folios"
    book_docsrc = root / "docsrc" / BOOK_DOCSRC

    smap = json.loads((ed_dir / "structure_map.json").read_text(encoding="utf-8"))
    fmap_raw = json.loads((ed_dir / "folio_map.json").read_text(encoding="utf-8"))
    folio_map_entries: dict[str, Any] = (
        fmap_raw.get("folios") if isinstance(fmap_raw.get("folios"), dict) else fmap_raw
    )

    audit = audit_edition_structure(ed_dir)
    containers: list[dict[str, Any]] = list(smap.get("collections") or [])
    smap_units: list[dict[str, Any]] = list(smap.get("units") or [])

    diffs: list[str] = []
    written_files: list[str] = []

    # 1. Sync Book Root & 4 Part .. collection:: containers
    coll_results = sync_collection_containers(book_docsrc, containers, write=do_write)
    for cr in coll_results:
        if cr.get("changed"):
            rel_c = str(cr.get("path") or "index.rst")
            diffs.append(rel_c)
            if do_write:
                written_files.append(rel_c)

    # 2. Sync French title page
    title_fr_src = ed_dir / "fr" / "title-fr.rst"
    if title_fr_src.is_file():
        tfr_text = title_fr_src.read_text(encoding="utf-8").rstrip() + "\n"
        if _write_if_changed(book_docsrc / "title-fr.rst", tfr_text, write=do_write):
            diffs.append("title-fr.rst")
            if do_write:
                written_files.append("title-fr.rst")

    # 3. Sync Book Root & 4 Part container summaries
    root_sum_src = ed_dir / "summaries" / "index.rst"
    if root_sum_src.is_file():
        rendered_root_sum = _render_summary_file(
            root_sum_src,
            tracks="English: index | French: title-fr | Summary: summary",
        )
        if _write_if_changed(book_docsrc / "summary.rst", rendered_root_sum, write=do_write):
            diffs.append("summary.rst")
            if do_write:
                written_files.append("summary.rst")

    seen_parts: set[str] = set()
    for u in smap_units:
        part = str(u.get("part") or "")
        if not part or part in seen_parts:
            continue
        seen_parts.add(part)
        part_sum_src = ed_dir / "summaries" / part / "index.rst"
        if part_sum_src.is_file():
            rendered_ps = _render_summary_file(part_sum_src)
            rel_ps = f"{part}/summary.rst"
            if _write_if_changed(book_docsrc / rel_ps, rendered_ps, write=do_write):
                diffs.append(rel_ps)
                if do_write:
                    written_files.append(rel_ps)

    # 4. Compile all 14 canonical leaf units in book order
    units_out: list[dict[str, Any]] = []

    for umeta in smap_units:
        slug = str(umeta["slug"])
        source_key = str(umeta.get("source_key") or slug)
        unit_dir = book_docsrc / slug
        folios: list[str] = [str(f) for f in umeta.get("folios") or []]
        folios_csv = ", ".join(folios)
        folio_first = folios[0] if folios else ""
        pages_str = str(umeta.get("pages") or "")
        page_first = str(umeta.get("page_first") or "")
        order_val = int(umeta.get("order") or 0)
        canon_id = str(umeta.get("canonical_id") or slug)
        title = str(umeta.get("title") or canon_id)
        bcrumb = str(umeta.get("breadcrumb_title") or canon_id)
        rubric = str(umeta.get("rubric") or "")
        excerpt = str(umeta.get("excerpt") or "")
        has_fr = bool(umeta.get("has_fr", False))
        tracks_str = (
            "English: index | French: fr | Summary: summary | Notes: notes"
            if has_fr
            else "English: index | Summary: summary | Notes: notes"
        )
        anchors = _dedupe_anchors(list(umeta.get("anchors") or []))

        changed_files: list[str] = []

        # Track 1: Primary 1905 English witness compiled from folios/<NNNN>.rst -> index.rst
        en_body, rubric_fn_refs = compile_unit_en_body(umeta, folios_dir)
        effective_rubric = rubric
        if rubric_fn_refs:
            refs_suffix = " ".join(f"[#{fid}]_" for fid in rubric_fn_refs)
            effective_rubric = f"{rubric} {refs_suffix}".strip()

        en_fm = _format_frontmatter(
            [
                ("layout", "book"),
                ("type", "section"),
                ("canonical_id", canon_id),
                ("order", str(order_val)),
                ("title", title),
                ("breadcrumb_title", bcrumb),
                ("tracks", tracks_str),
                ("folio", folio_first),
                ("folios", folios_csv),
                ("page", page_first),
                ("excerpt", excerpt),
            ]
        )
        en_parts: list[str] = [en_fm]
        if anchors:
            en_parts.append("\n".join(f".. _{a}:" for a in anchors))
        en_parts.append(_rst_heading(title, "="))
        if effective_rubric:
            en_parts.append(f".. rubric:: {effective_rubric}")
        en_parts.append(en_body)
        rendered_en = "\n\n".join(p for p in en_parts if p).rstrip() + "\n"
        if _write_if_changed(unit_dir / "index.rst", rendered_en, write=do_write):
            changed_files.append("index.rst")

        # Track 2: Synchronized 1902 French witness (when available) -> fr.rst
        fr_src = ed_dir / "fr" / f"{source_key}.rst"
        if has_fr and fr_src.is_file():
            rendered_fr = _render_fr_file(
                fr_src,
                unit=umeta,
                folios=folios,
                tracks=tracks_str,
            )
            if _write_if_changed(unit_dir / "fr.rst", rendered_fr, write=do_write):
                changed_files.append("fr.rst")

        # Track 3: Analytical Summary -> summary.rst
        sum_src = ed_dir / "summaries" / f"{source_key}.rst"
        if sum_src.is_file():
            rendered_sum = _render_summary_file(
                sum_src,
                folios_csv=folios_csv,
                folio_first=folio_first,
                tracks=tracks_str,
                order=order_val,
                breadcrumb_title=f"{bcrumb} Summary",
            )
            if _write_if_changed(unit_dir / "summary.rst", rendered_sum, write=do_write):
                changed_files.append("summary.rst")

        # Track 4: Scholarly Notes + Archival Folio Provenance -> notes.rst
        not_src = ed_dir / "notes" / f"{source_key}.rst"
        if not_src.is_file():
            rendered_not = _render_notes_file(
                not_src,
                unit=umeta,
                folios=folios,
                folio_map_entries=folio_map_entries,
                tracks=tracks_str,
            )
            if _write_if_changed(unit_dir / "notes.rst", rendered_not, write=do_write):
                changed_files.append("notes.rst")

        for cf in changed_files:
            rel_u = f"{slug}/{cf}"
            diffs.append(rel_u)
            if do_write:
                written_files.append(rel_u)

        units_out.append(
            {
                "unit": slug,
                "canonical_id": canon_id,
                "folios": folios,
                "pages": pages_str,
                "changed_files": changed_files,
            }
        )

    # 5. Compile concordance.rst & glossary.rst from JSON registries
    for app_rel in _render_apparatus_pages(ed_dir, book_docsrc, write=do_write):
        diffs.append(app_rel)
        if do_write:
            written_files.append(app_rel)

    # 6. Update docsrc/sources/_stats.rst.inc
    stats_info: dict[str, Any] | None = None
    if (root / "docsrc" / "sources").is_dir():
        stats_info = emit_repo_stats_rst(root, write=do_write)

    audit_ok = bool(audit.get("ok"))
    return {
        "edition": EDITION_SLUG,
        "audit": audit,
        "audit_ok": audit_ok,
        "ok": audit_ok and (do_write or not diffs),
        "collections": coll_results,
        "collections_count": len(coll_results),
        "units": units_out,
        "units_count": len(units_out),
        "stats": stats_info,
        "diffs": [] if do_write else diffs,
        "written": written_files,
    }


def assemble_all(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
    check: bool = False,
) -> dict[str, Any]:
    """Assemble all source-backed editions in ``geometor/poincare``.

    Args:
        repo_root: Optional repository root path.
        write: When True (and ``check`` is False), write updated RST files to disk.
        check: When True, perform a dry-run diff check without writing files.

    Returns:
        Assembly report dictionary from :func:`assemble_edition`.
    """
    return assemble_edition(repo_root=repo_root, write=write, check=check)


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for ``python -m geometor.poincare.assemble``.

    Args:
        argv: Optional sequence of CLI arguments.

    Returns:
        Exit status code (``0`` on success, ``1`` on audit failure or drift under ``--check``).
    """
    parser = argparse.ArgumentParser(
        description="Assemble docsrc/science_and_hypothesis/ deterministically from archival folios.",
    )
    parser.add_argument(
        "--repo",
        default=None,
        help="Path to repository root (default: auto-detected).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Dry-run audit and check for diffs without writing files.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit compact JSON assembly report.",
    )
    args = parser.parse_args(argv)
    res = assemble_edition(args.repo, write=not args.check, check=args.check)
    if args.as_json:
        print(json.dumps(res, indent=2, default=str))
    else:
        mode = "CHECK" if args.check else "ASSEMBLED"
        audit = res["audit"]
        print(
            f"[{mode}] poincare:{EDITION_SLUG}: "
            f"{audit['content_folios']}/{audit['total_scans']} content folios, "
            f"units={res['units_count']}, diffs={len(res['diffs'])}, audit_ok={res['audit_ok']}"
        )
        for d in res["diffs"][:15]:
            print(f"  ! diff -> {d}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
