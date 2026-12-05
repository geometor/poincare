=========
changelog
=========

0.2.0 (2026-12-04)
------------------

* **Complete 294-Scan Archival Folio Alignment (1905 London Walter Scott Edition)**:
  * Aligned all 294 archival page scans (``0002.png``–``0295.png``, Internet Archive ``scienceandhypoth00poinuoft``, University of Toronto Library copy ``Q 175 P75``) with verbatim ``<NNNN>.rst``, archival ``<NNNN>.notes.rst``, and ``<NNNN>.json`` manifests (0 Docutils warnings/errors across all 588 folio RST files) and cleaned ``pdf_manifest.json`` preserving 4 unavailable exterior board leaves under ``skipped_leaves``.
  * Transcribed all 102 body pages missing from the partial Wikisource text—Chapters VIII (*Energy and Thermo-dynamics*, pp. 123–139) and X–XIII (*Modern Physics*, *Probability*, *Optics & Electricity*, *Electro-dynamics*, pp. 160–244)—100% page-by-page via direct multimodal scan vision.
* **Complete 4-Part Canonical Book Codex & Deterministic Source-First Assembly**:
  * Expanded ``docsrc/science_and_hypothesis/`` into the complete canonical hierarchy: ``preface/`` plus ``part_01/``–``part_04/`` (all 13 Chapters, 14 leaf units, 5 declarative ``.. collection::`` containers, and universal ``summary.rst`` coverage).
  * Implemented ``geometor.poincare.assemble`` (``assemble_edition``, ``assemble_all``) compiling ``docsrc/science_and_hypothesis/`` 100% deterministically from ``resources/science_and_hypothesis/`` (``structure_map.json``, ``folio_map.json``, ``folios/``, ``fr/``, ``summaries/``, ``notes/``) with footer-only 4-digit ``:folios:`` badges, Archival Folio Provenance tables in every ``notes.rst``, seamless cross-folio hyphen healing, unified Poincaré Translation Dictionary table, all 8 interactive ``.euclid-graphic`` SVGs, and cold-rebuild byte-for-byte parity tests in ``tests/test_assemble.py``.
  * Linked ``Euclid VI.8`` to ``:ref:`Euclid VI.8 <euclid:vi.8>``` and achieved ``0/0`` strict compliance on ``publish audit-book --strict``.

0.1.4 (2026-11-15)
------------------

- Rebuilt codex documentation with ``photon-platform/publish`` ``v0.4.6`` so every inline ``.euclid-graphic`` SVG carries explicit ``viewBox`` pixel dimensions, per-diagram scoped ``<style>`` rules, and Nocturnal Codex dark/light theme parity.

0.1.3 (2026-11-15)
------------------

- Ensure canonical GEOMETOR ``logo.png`` and ``favicon.ico`` brand assets are provisioned in ``docsrc/_static/`` and rendered in site headers and browser tabs.

0.1.2 (2026-11-14)
------------------

- Standardized top-level ``About`` page (``docsrc/about/index.rst`` promoted to top header ``:order: 10``) with the three-pillar GEOMETOR semantic-extraction mission and archival provenance; retired ``docsrc/mission/`` stubs cleanly into Home and ``About``.

0.1.1 (2026-11-14)
------------------

* Standardized Book Title Page with publication metadata, reading instructions, and structured navigation.
* Added top-level Header Navigation (``Book``, ``People``, ``Bibliography``, ``Usage``) and dedicated Reader's Guide (``docsrc/usage/``).
* Enhanced ``People`` directory with featured Author and Translator biographical profiles.
* Standardized structural section headings and terminology in English across codex indices.

0.1.0 (2026-11-12)
------------------

* **Synchronized 4-Track Bilingual Book Codex (``docsrc/science_and_hypothesis/``)**:
  * Complete verbatim public-domain editions of Henri Poincaré's *La Science et l'Hypothèse* (Paris: Ernest Flammarion, 1902) paired with the 1905 authorized English translations by W. J. Greenstreet (with Sir Joseph Larmor's Preface) and G. B. Halsted (with Poincaré's Special American Preface and *Hilbert's Geometries*).
  * Runtime ``fr`` (*French (1902)*) companion track registered via ``geometor.poincare.sphinx_ext`` alongside *English*, *Summary*, and *Notes* across all four thematic units.
* **Exact Symbolic Conformal Hyperbolic Disk Engine (``geometor.poincare.disk``)**:
  * Zero-float ``SymPy`` + ``geometor.model`` straightedge-and-compass horizon circle inversion, orthogonal geodesic circles, cross-ratio & Wildberger Rational Hyperbolic Quadrance invariants, Lobachevskian horoparallels/ultraparallels, Pythagorean ideal triangle, Saccheri quadrilateral angular defect, Heated-Disk optical rays, Beltrami–Klein radial bridge, Dedekind cut, and stellar parallax conventionalism.
* **Interactive ``.euclid-graphic`` Figures & Cross-Corpus Apparatus**:
  * Eight exact-model SVG figures with bidirectional ``:g:`` hover highlighting and CSS2/CSS3 Inkscape + dark-mode support.
  * Compiled Translation Dictionary & Cross-Repository Concordance (``PC.01``–``PC.12``), Systematic Bibliography (23 citations), Prosopographical Index (28 persons), and Bilingual Glossary (18 entries).
