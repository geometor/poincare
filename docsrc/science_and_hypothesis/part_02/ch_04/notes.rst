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

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0084``–``0104`` (pp. 51–71) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/poincare/tree/main/resources/science_and_hypothesis/folios>`_ · `Edit this unit <https://github.com/geometor/poincare/tree/main/docsrc/science_and_hypothesis/part_02/ch_04>`_.
