# Three-dimensional elasticity cross-check

The model compares each frame half with the corresponding side of Revision A. A pass requires both the normal clamping resultant at free equilibrium and the lateral force for 0.50 mm splay of one antenna end to meet or exceed the A result. These are relative geometric checks. They do not certify manufactured strength, axial grip or Pico withdrawal force.

## Method

- The compressed inputs are the unloaded print STLs for analysis. The calculation reverses the print orientation in X for C so right means the C1 side. The A model uses both full-depth profiles. The C model uses its full 6.80 mm section except over C1. There the 1.80 mm roof extends over the full 7.40 mm width of the cut, omitting the two R1.20 transitions. This removes a small amount of material and allows for the weakening of the bridge. It is an approximation, not a rigorous bound on contact force or stress.
- Each half is extruded from the print-bed profile using six-node wedge elements, integrated at three points in each triangle and two through each layer. A plane of symmetry restrains X on the centreline. A further three constraints suppress rigid motion only. Each model represents a mirrored pair of its own side, so the results exclude coupling due to left-right asymmetry. The two runs per side use XY spacings of 0.48 and 0.36 mm and target vertical spacings of 0.60 and 0.50 mm. The actual Z layers divide each thickness evenly.
- Small-strain linear isotropic elasticity uses Poisson ratio 0.35. Both materials have unit modulus in the simulation, so the comparison assumes equal effective material properties. Rigid 2.54 mm wide header bodies can rotate and translate within the XY plane. Unilateral, frictionless contact applies on the confronting side walls only. There is no end-stop reaction. Free roll adds rotation about the long axis of the strip. A second case holds the header upright.
- The first load case allows the header to find equilibrium. The second increases the antenna-end offset by 0.50 mm from this equilibrium, leaving the USB end free to slide laterally. Neither load case includes the Pico, solder joints or PCB.
- In comparison.csv the force columns marked norm represent one force divided by Young's modulus and multiplied by one million, using mm dimensions. These are not newtons. C/A ratios are dimensionless. The grip column uses the sum of the outer contact reactions at equilibrium. Splay uses the lateral reaction at the antenna end under displacement. These two quantities are distinct from frictional sliding or extraction.

## Reproduction

On Linux with Python 3.12, NumPy 2.3.5, SciPy 1.17.0, trimesh 5.2.6, Shapely 2.2.0 and SuiteSparse libcholmod.so.5, run from this directory.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 solve.py A,C left,right .48 .60
python3 solve.py A,C left,right .36 .50
```

The solver uses a real-valued, 32-bit-index CHOLMOD interface. Each load case checks the equilibrium residual, compression-only active contact, nonpenetration and work balance. The first two entries in tip/USB/roll are transverse offsets at the two ends. The third is roll in radians. DeltaZ is the displacement range in the arm around C1. Assembly and run times depend on the computer. The recorded runs predate the addition of optional strain reporting. The force calculation is unchanged.

Printed anisotropy, wear, shrinkage, heat, creep, yield, fatigue, detailed contact shape and friction are outside this calculation. Test a representative print and the actual housings before committing hardware.

## Strain indication

The coarse mesh replay in strain_records.txt reports maximum tensile principal engineering strain at wedge centroids during nominal free-roll equilibrium. The arm-root search covers local |X| above 8.8 mm and Y at least 18 mm. The bridge search covers |X| above 9 mm and Y between −3.5 and 6 mm. The equivalent zone on the left and on A contains solid arm material. The C results are 0.335% at the left root, 0.351% at the right root and 0.072% in the right bridge region. The A root values were 0.186% left and 0.188% right. Centroid peaks depend on mesh spacing, rounding and the simplified square recess. They are indicative local strains, with no material-specific allowable or safety factor. The 99th percentile is by element count. These numbers do not estimate cyclic life.
