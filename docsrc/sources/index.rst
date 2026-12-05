:navigation: header
:order: 11
:nav_title: Sources
:breadcrumb_title: Sources

.. _sources:

=======
Sources
=======

.. rubric:: Primary Witnesses, Semantic Assembly & Graphics Provenance

*Science and Hypothesis* is compiled deterministically from 294 visually verified archival page scans of the 1905 London Walter Scott edition (`scienceandhypoth00poinuoft`, University of Toronto Library copy) collated with the 1902 Flammarion French edition into a complete four-part Digital Scriptorium Book Codex (Prefaces + Parts I–IV, Chapters I–XIII).

Semantic Assembly & Graphics
----------------------------

* **Source-First Folio Assembly (`publish assemble`)** — Every chapter of ``docsrc/science_and_hypothesis/`` compiles deterministically via ``geometor.poincare.assemble`` from ``resources/science_and_hypothesis/`` (``folios/0002..0295.{png,rst,notes.rst,json}``, ``structure_map.json``, ``folio_map.json``, ``fr/``, ``summaries/``, and ``notes/``), healing cross-folio hyphenations and sentence breaks while emitting footer-only 4-digit ``:folios:`` badges and GitHub/Internet Archive provenance tables in ``notes.rst``.
* **Parallel Track Assembly & Interactive SVGs** — Synchronized folder-per-unit codex tracks (English · French 1902 · Summary · Notes) pair verbatim primary witnesses with eight exact-model ``.euclid-graphic`` SVGs (``geometor.poincare.disk``) carrying 155 interactive ``:g:`` bindings.

.. include:: _stats.rst.inc

Specimen Pages
--------------

* :doc:`Prefaces & Introduction </science_and_hypothesis/preface/index>` — Greenstreet's Translator's Note, Larmor's Cambridge Introduction, and Poincaré's Author's Preface (folios ``0014``, ``0016``–``0032``).
* :doc:`Chapter I: On the Nature of Mathematical Reasoning </science_and_hypothesis/part_01/ch_01/index>` — Opening chapter of Part I (*Number and Magnitude*, folios ``0034``–``0049``).
* :doc:`Chapter III: Non-Euclidean Geometries </science_and_hypothesis/part_02/ch_03/index>` — Poincaré's Translation Dictionary and four interactive hyperbolic disk figures (folios ``0068``–``0083``).
* :doc:`Chapter XIII: Electro-dynamics </science_and_hypothesis/part_04/ch_13/index>` — Concluding chapter of Part IV (*Nature*), transcribed directly from scans ``0258``–``0277``.

Apparatus Scope
---------------

Primary witnesses and assembly provenance are documented here; works cited inside the primary texts live in :doc:`Bibliography </bibliography/index>`, while cross-corpus mappings and downstream mathematical lineage live in :doc:`Concordance </concordance/index>`.

Primary Witnesses & Critical Editions
-------------------------------------

.. source-directory::
   :sort: year
