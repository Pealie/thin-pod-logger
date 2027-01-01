# In-plane comparison of Revision C with Revision A

This reuses the earlier A/B test definitions with the C shape and a variable thickness in the pocket. Both frames come from the compressed print meshes in the adjacent Elastic3D directory. C is reversed in X so the right side of the assembled unit lies above C1. The complete cross-section is present on the print bed. The calculations use millimetres.

Run `python compare.py` in this directory with Python 3.12, NumPy 2.3.5, SciPy 1.17.0, trimesh 5.2.6 and Shapely 2.2.0. The files replay.csv and replay.txt are fresh outputs. Compare them with comparison.csv and raw.txt. Before packaging, the force ratios were reproduced with the supplied inputs at the precision shown.

The elastic calculation uses constant-strain triangular plane-stress elements. On each half the centreline is fixed in X and one centreline point is fixed in Y. Both meshes use a common unit Young’s modulus and Poisson ratio 0.35. A has uniform 4.80 mm thickness. C is 6.80 mm except in the right arm, where the 1.80 mm roof and two R1.20 mm transitions set the element thickness at each centroid. This approximation neglects twist. The separate 3D model allows twist and removes the fillets from the roof. The different discretisations give different results. The comparison uses the smaller increase from the two models as the more cautious indication. It is not a guaranteed lower bound.

The housing is rigid. The contact model enforces compression-only side forces, no friction and no end-bearing load. The symmetric half-frame models represent both left and right as independent mirrored pairs. The six force ratios in each CSV row correspond to the outer-arm normal contact reaction in free equilibrium followed by antenna-end lateral reactions for imposed outward moves of 0.05, 0.10, 0.25, 0.50 and 1.00 mm. Each displacement is measured from the free equilibrium, with the USB end free to rotate and slide laterally. All comparisons are C divided by the equivalent A result for that side. A ratio above 1 means a larger modelled force.

The raw log begins each shape with an additional check holding both ends on their nominal centres. This check is excluded from the comparison. The two tipforce values represent reactions at the antenna and USB ends in that order. Force entries in the raw log are normalised by the elastic modulus and multiplied by one million. The units are not newtons.

Three target in-plane mesh spacings test the nominal 2.54 mm housings. A sensitivity check varies housing width by ±0.05 mm on the 0.12 mm mesh, holding the inner seating face fixed. These extra cases compare spring loads only. They do not establish PCB tail fit for different header widths.

Friction, print anisotropy, latching, heat, creep, ageing, the Pico, solder joints, housing tolerances beyond the stated cases and RF behaviour lie outside these checks. The manufactured assembly needs the comparison in the guide.
