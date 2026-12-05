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

Archival Folio Provenance
-------------------------

Primary scanned English witness: Henri Poincaré, *Science and Hypothesis*, translated by W. J. Greenstreet with a Preface by J. Larmor (London and Newcastle-on-Tyne: The Walter Scott Publishing Co., Ltd., 1905; University of Toronto Library copy, Internet Archive `scienceandhypoth00poinuoft <https://archive.org/details/scienceandhypoth00poinuoft>`__).

.. list-table::
   :header-rows: 1
   :widths: 12 12 22 54

   * - Folio
     - 1905 p.
     - Internet Archive
     - GitHub Witness Assets
   * - ``0050``
     - 17
     - `leaf n49 <https://archive.org/details/scienceandhypoth00poinuoft/page/n49/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0050.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0050.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0050.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0050.json>`__
   * - ``0051``
     - 18
     - `leaf n50 <https://archive.org/details/scienceandhypoth00poinuoft/page/n50/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0051.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0051.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0051.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0051.json>`__
   * - ``0052``
     - 19
     - `leaf n51 <https://archive.org/details/scienceandhypoth00poinuoft/page/n51/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0052.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0052.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0052.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0052.json>`__
   * - ``0053``
     - 20
     - `leaf n52 <https://archive.org/details/scienceandhypoth00poinuoft/page/n52/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0053.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0053.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0053.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0053.json>`__
   * - ``0054``
     - 21
     - `leaf n53 <https://archive.org/details/scienceandhypoth00poinuoft/page/n53/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0054.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0054.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0054.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0054.json>`__
   * - ``0055``
     - 22
     - `leaf n54 <https://archive.org/details/scienceandhypoth00poinuoft/page/n54/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0055.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0055.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0055.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0055.json>`__
   * - ``0056``
     - 23
     - `leaf n55 <https://archive.org/details/scienceandhypoth00poinuoft/page/n55/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0056.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0056.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0056.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0056.json>`__
   * - ``0057``
     - 24
     - `leaf n56 <https://archive.org/details/scienceandhypoth00poinuoft/page/n56/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0057.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0057.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0057.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0057.json>`__
   * - ``0058``
     - 25
     - `leaf n57 <https://archive.org/details/scienceandhypoth00poinuoft/page/n57/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0058.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0058.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0058.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0058.json>`__
   * - ``0059``
     - 26
     - `leaf n58 <https://archive.org/details/scienceandhypoth00poinuoft/page/n58/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0059.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0059.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0059.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0059.json>`__
   * - ``0060``
     - 27
     - `leaf n59 <https://archive.org/details/scienceandhypoth00poinuoft/page/n59/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0060.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0060.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0060.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0060.json>`__
   * - ``0061``
     - 28
     - `leaf n60 <https://archive.org/details/scienceandhypoth00poinuoft/page/n60/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0061.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0061.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0061.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0061.json>`__
   * - ``0062``
     - 29
     - `leaf n61 <https://archive.org/details/scienceandhypoth00poinuoft/page/n61/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0062.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0062.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0062.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0062.json>`__
   * - ``0063``
     - 30
     - `leaf n62 <https://archive.org/details/scienceandhypoth00poinuoft/page/n62/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0063.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0063.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0063.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0063.json>`__
   * - ``0064``
     - 31
     - `leaf n63 <https://archive.org/details/scienceandhypoth00poinuoft/page/n63/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0064.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0064.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0064.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0064.json>`__
   * - ``0065``
     - 32
     - `leaf n64 <https://archive.org/details/scienceandhypoth00poinuoft/page/n64/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0065.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0065.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0065.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0065.json>`__
   * - ``0066``
     - 33
     - `leaf n65 <https://archive.org/details/scienceandhypoth00poinuoft/page/n65/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0066.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0066.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0066.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0066.json>`__
   * - ``0067``
     - 34
     - `leaf n66 <https://archive.org/details/scienceandhypoth00poinuoft/page/n66/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0067.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0067.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0067.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0067.json>`__
