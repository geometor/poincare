:layout: book
:type: notes
:canonical_id: Chapter IV
:order: 2
:title: Chapter IV: Space and Geometry — Scholarly Notes
:breadcrumb_title: Chapter IV Notes
:tracks: English: index | French: fr | Summary: summary | Notes: notes
:folio: 0084
:folios: 0084, 0085, 0086, 0087, 0088, 0089, 0090, 0091, 0092, 0093, 0094, 0095, 0096, 0097, 0098, 0099, 0100, 0101, 0102, 0103, 0104

.. _science-and-hypothesis-part-02-ch-04-notes:
.. _science-and-hypothesis-ch-04-notes:
.. _science-and-hypothesis-unit-3-notes:

Chapter IV: Space and Geometry — Scholarly Notes
================================================

.. rubric:: The Heated-Disk Conformal Metric, Fermat's Principle & the Beltrami–Klein Bridge

1. Fermat's Principle in the Heated Disk (:math:`n \propto (R^2 - r^2)^{-1}`)
-----------------------------------------------------------------------------

In Chapter IV (FR pp. 84–87 / EN pp. 65–68; ``Fig. 6``, :ref:`Concordance PC.09 <concordance>`), :person:`Poincaré <poincare>` endows the open disk :math:`r < R` (normalized to :math:`R = 1`) with two coupled physical laws:

1. **Thermal Ruler Law**: A ruler of nominal length :math:`ds_H` placed at Euclidean radius :math:`r = \sqrt{x^2 + y^2}` contracts to Euclidean length :math:`ds_E \propto (1 - r^2)\,ds_H`, inducing the **Poincaré conformal metric**:

   .. math::

      ds_H = \frac{2\,\sqrt{dx^2 + dy^2}}{1 - (x^2 + y^2)} \quad (K = -1).

2. **Optical Refraction Law**: With refractive index :math:`n(x, y) = \frac{2}{1 - (x^2 + y^2)}`, Fermat's principle of least optical time :math:`\delta \int n(x, y)\,ds_E = 0` minimizes the exact same hyperbolic arc-length functional :math:`\int ds_H`! Hence **every optical ray in Poincaré's heated enclosure is an exact circular arc orthogonal to** :math:`\partial\Omega`, constructed symbolically over :math:`\mathbb{Q}` in :func:`geometor.poincare.disk.construct_heated_disk_optical_rays`.

2. Klein's *Erlanger Programm* & the Straightedge Beltrami–Klein Bridge (``Fig. 7``)
------------------------------------------------------------------------------------

Chapter IV's thesis—that *"the object of geometry is the study of a particular group"*—is Poincaré's epistemological synthesis of :person:`Felix Klein <klein>`'s 1872 *Erlanger Programm* (:cite:`Klein 1872 <klein-1872>`, digitized in ``geometor/klein``) and :person:`Sophus Lie <lie>`'s classification of Riemann–Helmholtz–Lie mobility groups (cf. :person:`Helmholtz <helmholtz>` 1868).

How does Klein and :person:`Beltrami <beltrami>`'s **projective disk model** (:cite:`Beltrami 1868 <beltrami-1868>`, interactive CindyJS applets in ``geometor/codes``), where hyperbolic lines are **straight Euclidean chords** :math:`UV`, relate to Poincaré's **conformal disk model**, where hyperbolic lines are **orthogonal circular arcs** :math:`\overset{\frown}{UV}`?

In :func:`geometor.poincare.disk.construct_beltrami_klein_bridge` (``Fig. 7``, :ref:`Concordance PC.10 <concordance>`), we prove a remarkable **purely algebraic straightedge theorem** over :math:`\mathbb{Q}`:

* Let :math:`U, V \in \partial\Omega` be the shared ideal endpoints of a hyperbolic line, so the orthogonal Poincaré circle satisfies :math:`x^2 + y^2 - 2(c_x x + c_y y) + 1 = 0` and the radical axis (straight Beltrami–Klein chord :math:`UV`) satisfies :math:`c_x X + c_y Y = 1`.
* For *any* point :math:`P = (x, y)` on the Poincaré circular arc :math:`\overset{\frown}{UV}`, :math:`c_x x + c_y y = \frac{1 + x^2 + y^2}{2}`.
* Therefore, projecting :math:`P` **radially from the disk center** :math:`O(0, 0)` via the Weierstrass map

  .. math::

     K(P) = \frac{2P}{1 + \|P\|^2} = \left(\frac{2x}{1 + x^2 + y^2},\; \frac{2y}{1 + x^2 + y^2}\right)

  satisfies :math:`c_x K_x + c_y K_y = \frac{2(c_x x + c_y y)}{1 + x^2 + y^2} = 1`, proving that **the Euclidean straight line** :math:`OP` **meets the straight chord** :math:`UV` **at the exact Beltrami–Klein image** :math:`K(P)`! Furthermore, the conformal quadrance :math:`\tau(P_1, P_2)` induces the exact Cayley–Klein chordal quadrance :math:`q_{\mathrm{CK}}(K_1, K_2) = \frac{4\tau}{(1 + \tau)^2}` on the projective model.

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
   * - ``0084``
     - 51
     - `leaf n83 <https://archive.org/details/scienceandhypoth00poinuoft/page/n83/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0084.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0084.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0084.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0084.json>`__
   * - ``0085``
     - 52
     - `leaf n84 <https://archive.org/details/scienceandhypoth00poinuoft/page/n84/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0085.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0085.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0085.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0085.json>`__
   * - ``0086``
     - 53
     - `leaf n85 <https://archive.org/details/scienceandhypoth00poinuoft/page/n85/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0086.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0086.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0086.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0086.json>`__
   * - ``0087``
     - 54
     - `leaf n86 <https://archive.org/details/scienceandhypoth00poinuoft/page/n86/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0087.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0087.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0087.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0087.json>`__
   * - ``0088``
     - 55
     - `leaf n87 <https://archive.org/details/scienceandhypoth00poinuoft/page/n87/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0088.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0088.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0088.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0088.json>`__
   * - ``0089``
     - 56
     - `leaf n88 <https://archive.org/details/scienceandhypoth00poinuoft/page/n88/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0089.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0089.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0089.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0089.json>`__
   * - ``0090``
     - 57
     - `leaf n89 <https://archive.org/details/scienceandhypoth00poinuoft/page/n89/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0090.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0090.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0090.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0090.json>`__
   * - ``0091``
     - 58
     - `leaf n90 <https://archive.org/details/scienceandhypoth00poinuoft/page/n90/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0091.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0091.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0091.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0091.json>`__
   * - ``0092``
     - 59
     - `leaf n91 <https://archive.org/details/scienceandhypoth00poinuoft/page/n91/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0092.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0092.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0092.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0092.json>`__
   * - ``0093``
     - 60
     - `leaf n92 <https://archive.org/details/scienceandhypoth00poinuoft/page/n92/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0093.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0093.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0093.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0093.json>`__
   * - ``0094``
     - 61
     - `leaf n93 <https://archive.org/details/scienceandhypoth00poinuoft/page/n93/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0094.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0094.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0094.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0094.json>`__
   * - ``0095``
     - 62
     - `leaf n94 <https://archive.org/details/scienceandhypoth00poinuoft/page/n94/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0095.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0095.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0095.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0095.json>`__
   * - ``0096``
     - 63
     - `leaf n95 <https://archive.org/details/scienceandhypoth00poinuoft/page/n95/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0096.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0096.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0096.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0096.json>`__
   * - ``0097``
     - 64
     - `leaf n96 <https://archive.org/details/scienceandhypoth00poinuoft/page/n96/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0097.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0097.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0097.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0097.json>`__
   * - ``0098``
     - 65
     - `leaf n97 <https://archive.org/details/scienceandhypoth00poinuoft/page/n97/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0098.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0098.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0098.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0098.json>`__
   * - ``0099``
     - 66
     - `leaf n98 <https://archive.org/details/scienceandhypoth00poinuoft/page/n98/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0099.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0099.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0099.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0099.json>`__
   * - ``0100``
     - 67
     - `leaf n99 <https://archive.org/details/scienceandhypoth00poinuoft/page/n99/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0100.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0100.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0100.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0100.json>`__
   * - ``0101``
     - 68
     - `leaf n100 <https://archive.org/details/scienceandhypoth00poinuoft/page/n100/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0101.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0101.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0101.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0101.json>`__
   * - ``0102``
     - 69
     - `leaf n101 <https://archive.org/details/scienceandhypoth00poinuoft/page/n101/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0102.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0102.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0102.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0102.json>`__
   * - ``0103``
     - 70
     - `leaf n102 <https://archive.org/details/scienceandhypoth00poinuoft/page/n102/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0103.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0103.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0103.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0103.json>`__
   * - ``0104``
     - 71
     - `leaf n103 <https://archive.org/details/scienceandhypoth00poinuoft/page/n103/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0104.png>`__ · `Transcription (.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0104.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0104.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/poincare/blob/main/resources/science_and_hypothesis/folios/0104.json>`__
