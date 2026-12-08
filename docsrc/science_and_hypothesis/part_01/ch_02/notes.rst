:layout: book
:type: notes
:canonical_id: Chapter II
:order: 2
:title: Chapter II: Mathematical Magnitude and Experiment — Scholarly Notes
:breadcrumb_title: Chapter II Notes
:tracks: English: index | French: fr | Summary: summary | Notes: notes
:folio: 0050
:folios: 0050, 0051, 0052, 0053, 0054, 0055, 0056, 0057, 0058, 0059, 0060, 0061, 0062, 0063, 0064, 0065, 0066, 0067

.. _science-and-hypothesis-part-01-ch-02-notes:
.. _science-and-hypothesis-ch-02-notes:

Chapter II: Mathematical Magnitude and Experiment — Scholarly Notes
===================================================================

.. rubric:: Philological Collation & Symbolic Realization (Chapter II)

1. Philological Collation: The *Kronecker* vs. *Dedekind* Textual Variant
-------------------------------------------------------------------------

Collating the 1902 Flammarion French text (:cite:`Poincaré 1902 <poincare-1902>`, pp. 31–40) against :person:`Greenstreet <greenstreet>`'s 1905 English translation (:cite:`Greenstreet 1905 <poincare-1905-greenstreet>`, pp. 19–27) uncovers one of the most instructive textual strata in *La Science et l'Hypothèse*:

* In Poincaré's original January 1893 essay *"Le continu mathématique"* (*Revue de Métaphysique et de Morale*, Vol. 1, pp. 26–34), Poincaré inadvertently wrote **Kronecker** where he described :person:`Richard Dedekind <dedekind>`'s 1872 *Stetigkeit und irrationale Zahlen* definition of irrational numbers by cuts (*Schnitte* / *coupures*) of :math:`\mathbb{Q}`.
* When revising the essay for Ernest Flammarion, Poincaré corrected the attribution on French pp. 32–33 to **M. Dedekind** (*« Voyons donc quelle est la définition de M. Dedekind »* and *« au point de vue de M. Dedekind, le nombre incommensurable* :math:`\sqrt{2}`... *»*), while overlooking a single residual occurrence on p. 40 (*« Nous reconnaissons là la conception de Kronecker »*).
* :person:`Greenstreet <greenstreet>`'s 1905 translation—working from an early impression retaining the 1893 reading—prints *"Kronecker"* at all three places (EN pp. 20, 21, 26), whereas :person:`Halsted <halsted>`'s 1905 American edition (:cite:`Halsted 1905 <poincare-1905-halsted>`) follows the corrected Flammarion text (*Dedekind* on pp. 32–33). Both witnesses are preserved *verbatim* in their respective tracks here so the editorial evolution remains transparent.

2. Exact Symbolic Realization in ``geometor.poincare`` (``Fig. 1``)
-------------------------------------------------------------------

In :func:`geometor.poincare.disk.construct_dedekind_continuum_cut`, Chapter II's crucial example (FR p. 39 / EN p. 26)—that over the first-order continuum :math:`\mathbb{Q}^2` a circle and a square's diagonal miss one another without :term:`Dedekind cuts <coupure-de-dedekind>`—is modeled with **zero floating-point approximations**:

* Over :math:`\mathbb{Q}`, the perceptual threshold points :math:`Q_1 = (2/3, 0)` and :math:`Q_2 = (3/4, 0)` satisfy :math:`Q(O, Q_1) = 4/9 < 1/2 < 9/16 = Q(O, Q_2)`, illustrating :person:`Fechner <fechner>`'s indistinguishability band around the cut.
* In ``geometor.model``, intersecting the exact diagonal line :math:`x - y = 0` through :math:`O(0,0)` and :math:`S(1,1)` with the unit horizon circle :math:`\Omega: x^2 + y^2 = 1` creates the quadratic extension :math:`\mathbb{Q}(\sqrt{2})` and yields the exact cut point :math:`D = (\frac{\sqrt{2}}{2}, \frac{\sqrt{2}}{2})` with rational quadrance :math:`Q(O, D_x) = \frac{1}{2}` verified symbolically via ``sp.simplify``.

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0050``–``0067`` (pp. 17–34) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/poincare/tree/main/resources/science_and_hypothesis/folios>`_ · `Edit this unit <https://github.com/geometor/poincare/tree/main/docsrc/science_and_hypothesis/part_01/ch_02>`_.
