:layout: book
:type: notes
:canonical_id: Chapter III
:order: 1
:title: Chapter III: Non-Euclidean Geometries — Scholarly Notes
:breadcrumb_title: Chapter III Notes
:tracks: English: index | French: fr | Summary: summary | Notes: notes
:folio: 0068
:folios: 0068, 0069, 0070, 0071, 0072, 0073, 0074, 0075, 0076, 0077, 0078, 0079, 0080, 0081, 0082, 0083

.. _science-and-hypothesis-part-02-ch-03-notes:
.. _science-and-hypothesis-ch-03-notes:
.. _science-and-hypothesis-unit-2-notes:

Chapter III: Non-Euclidean Geometries — Scholarly Notes
=======================================================

.. rubric:: Inversion Geometry, Cross-Ratios, Saccheri Defect & Chromogeometry

1. Circle Inversion & Orthogonal Circles (``geometor/casey`` & ``geometor/lemoine``)
------------------------------------------------------------------------------------

Poincaré's :term:`Translation Dictionary <dictionnaire-poincare>` (``Fig. 2``, :ref:`Concordance PC.04 <concordance>`) rests synthetically on two classical pillars digitized in the GEOMETOR canon:

* **Casey's Orthogonal Circle Criterion (``geometor/casey``)**: In :person:`John Casey <casey>`'s *Sequel to Euclid* (:cite:`Casey 1888 <casey-1888>`, Book III & Book VI Section V), a circle :math:`\mathcal{C}(C, r)` cuts the unit horizon :math:`\Omega: x^2 + y^2 = 1` orthogonally if and only if the power of :math:`O` with respect to :math:`\mathcal{C}` equals :math:`R_\Omega^2 = 1`, i.e. :math:`|OC|^2 - r^2 = 1`, which holds if and only if :math:`\mathcal{C}` passes through the :term:`horizon inverse <inversion-orthogonale>` :math:`P^* = P / \|P\|^2` of every point :math:`P \in \mathcal{C}`.
* **Lemoine's 1902 *Géométrographie* (``geometor/lemoine``)**: Published in Paris in 1902—the exact year of *La Science et l'Hypothèse*—:person:`Émile Lemoine <lemoine>`'s :cite:`*Géométrographie* <lemoine-1902>` analyzes ruler-and-compass inversion via :ref:`Euclid VI.8 <euclid:vi.8>` (:cite:`Heath 1908 <euclid-heath-1908>`): erecting the perpendicular chord :math:`T_1 T_2 \perp OP` inside :math:`\Omega` and taking the pole where the tangents at :math:`T_1, T_2` meet ray :math:`OP` constructs :math:`P^*` over the exact base field :math:`\mathbb{Q}(P)` without introducing a single extraneous radical! In :func:`geometor.poincare.disk.construct_hyperbolic_geodesic`, for :math:`P=(1/2, 1/4)` and :math:`Q=(-2/5, 2/5)`, this yields exact rational :math:`P^*=(8/5, 4/5)` and circumcenter :math:`C=(9/16, 33/16)` with :math:`|OC|^2 - r^2 = \frac{1170}{256} - \frac{914}{256} = 1`.

2. Cross-Ratio Metric & Wildberger's Rational Hyperbolic Quadrance (``geometor/pappus`` & ``geometor/wildberger``)
------------------------------------------------------------------------------------------------------------------

Poincaré defines the distance between :math:`P, Q \in \mathbb{D}` via :person:`Pappus <pappus>`'s anharmonic ratio :math:`\chi(P, Q; U, V) = \frac{|PV|\cdot|QU|}{|PU|\cdot|QV|}`. In :func:`geometor.poincare.disk.hyperbolic_cross_ratio_and_quadrance` (:ref:`Concordance PC.05 <concordance>`), this classical logarithmic formula is united with :person:`Norman Wildberger <wildberger>`'s transcendental-free **Universal Hyperbolic Geometry** (:cite:`Wildberger 2005/2013 <wildberger-2005>`, ``geometor/wildberger``):

.. math::

   \tau(P, Q) = \frac{\|P - Q\|^2}{\|1 - \overline{P}Q\|^2} \in \mathbb{Q}, \qquad
   q_{\mathrm{UHG}}(P, Q) = -\frac{4\tau(P, Q)}{\bigl(1 - \tau(P, Q)\bigr)^2} = -\frac{(\chi^2 - 1)^2}{4\chi^2}.

Whenever :math:`P, Q \in \mathbb{Q}^2 \cap \mathbb{D}`, both the conformal quadrance :math:`\tau(P, Q) = \tanh^2(d_H/2)` and Wildberger's hyperbolic quadrance :math:`q_{\mathrm{UHG}}(P, Q) = -\sinh^2(d_H)` remain **100% rational numbers** even when the ideal endpoints :math:`U, V` lie in a quadratic field :math:`\mathbb{Q}(\sqrt{d})`!

3. Postulate V, Ideal Triangles & Saccheri's Acute Summit (``geometor/euclid``, ``geometor/elements``)
------------------------------------------------------------------------------------------------------

Figures 3–5 realize in exact rational arithmetic the classic counterexamples to Euclid's Fifth Postulate (`G.1`–`G.28` neutral core in ``geometor/elements``):

* **Horoparallels & Ultraparallels (``Fig. 3``)**: Over base line :math:`L_{\mathrm{hyp}}` with Pythagorean endpoints :math:`U_L(4/5, -3/5), V_L(-4/5, -3/5)`, point :math:`P(1/6, 2/5)` admits two limiting :term:`horoparallels <horoparallele>` sharing :math:`U_L` or :math:`V_L` on :math:`\partial\Omega` and infinitely many :term:`ultraparallels <ultraparallele>` strictly disjoint in :math:`\overline{\mathbb{D}}`.
* **Rational Ideal Triangle (``Fig. 4``)**: Vertices :math:`U_1(1,0), U_2(-3/5,4/5), U_3(-3/5,-4/5)` produce orthogonal side circles with pure rational centers :math:`(1,2), (1,-2), (-5/3,0)`, radii :math:`(2, 2, 4/3)`, and exact tangent spreads :math:`(0,0,0)`—realizing Gauss and Lobachevsky's maximum finite area :math:`\pi` at angle sum :math:`0`.
* **Saccheri Quadrilateral (``Fig. 5``)**: Over :math:`A_1(-1/3,0), A_2(1/3,0)`, erecting equal hyperbolic legs (:math:`q_{\mathrm{UHG}} = -225/64`) to :math:`B_1(-17/39, 20/39)` and :math:`B_2(17/39, 20/39)` refutes :person:`Saccheri <saccheri>`'s Right Angle Hypothesis by an exact rational inequality: the summit spread at :math:`B_1, B_2` is :math:`s = \frac{64}{145} < 1`.

4. Poincaré's Fourth Geometry & Chromogeometry's Red Metric
-----------------------------------------------------------

Poincaré's little-known **Fourth Geometry** (FR pp. 60–61 / EN p. 46; :ref:`Concordance PC.07 <concordance>`) corresponds geometrically to the **exterior** :math:`x^2 + y^2 > 1` of the fundamental horizon (de Sitter / single-sheeted hyperboloid plane of signature :math:`(+, -)`), where lines tangent to :math:`\Omega` are **null (isotropic) lines perpendicular to themselves** (:math:`Q_{\mathrm{red}}(v, v) = 0`)—directly anticipating Minkowski spacetime (1905–1908) and Wildberger's **Red relativistic metric** in Chromogeometry (``geometor/wildberger``).

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0068``–``0083`` (pp. 35–50) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/poincare/tree/main/resources/science_and_hypothesis/folios>`_ · `Edit this unit <https://github.com/geometor/poincare/tree/main/docsrc/science_and_hypothesis/part_02/ch_03>`_.
