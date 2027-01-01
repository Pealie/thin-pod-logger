# Thin-Pod logger • Pico 2 W socket • Revision C

**Result — suitable for a prototype print.** The two nominally loaded long arms meet or exceed the Revision A comparison values in the planar and 3D elastic models. The smallest improvement in the fine nominal comparisons is 16% for lateral resistance on the left. Physical grip, slip and long-term retention have yet to be measured.

The printed carrier holds two straight 1 × 20 female headers as one unit for handling and soldering. Their tails enter the existing Thin-Pod logger Rev A PCB directly. After soldering, the metal socket contacts retain the Pico. The frame adds no latch to the Pico. This is a mechanical accessory. No PCB edits are needed for the checked dimensions.

## Print

1. Read Pico2W_DIL_C_guide.pdf. Measure the plastic housing on both strips, including ribs and end overhang. Nominal length × width × height is 51.18 × 2.54 × 8.50 mm. Contacts are centred. Pitch is 2.54 mm, row spacing 17.78 mm and the span of 20 positions is 48.26 mm. Check the tails against the actual finished holes, and the female contacts against the 0.64 mm male pins.
2. Print one Print/01_Fit_coupon_C.stl. Slide each housing from the open end to the USB stop. Look for spring recovery, no whitening or cracks and no binding. The coupon duplicates the right arm including its recess. Its inner guide is more flexible than the full frame. It only screens the fit.
3. Print Print/Pico2W_DIL_C_plate.3mf once, or Print/02_Socket_frame_C.stl once and Print/03_Height_shim_C_print_two.stl twice. The 3MF contains the same three solids, with no printer profile. Use the unloaded print files. Keep the supplied orientation, pocket open upwards and full top face on the bed. With the closed USB end uppermost in plan, the recess is on the left during printing. Do not mirror the files.

Start with plain unfilled PETG, a 0.4 mm nozzle, 0.20 mm layers, four walls, 100% infill and no supports. Use 100% scale. Nominal frame size is 28.90 wide × 41.35 long × 6.80 high in mm. The 1.80 mm roof prints first over nine layers. Each 0.80 mm shim takes four layers. Remove first-layer flare from the locating edges and inspect the slots. Print settings and material have not been bench qualified.

## Assembly and critical dimensions

- Keep the frame face down, as printed. Rest the two solid crossbars on the supplied loose shims. With USB at the top the pin 1 hole is on the right. Centre the shims transversely at Y +23.10 and −11.70. The recess faces upwards on the left. With socket mouths flat on the same surface, slide the housings in lengthways from the open end until they reach their stops. Ease the outer arms out only as required. Never push on a solder tail.
- Remove the shims and turn the frame over about its long axis. The small hole identifies pin 1, GP0, to the left of the USB notch. The recess belongs underneath the right arm, above C1. The housing mouths should stand 0.80 mm above the frame. The frame has no plastic floor beneath the two strips.
- Before soldering, disconnect power and J1. Dry-fit the populated PCB. All 40 tails must enter freely with both housing bases seated. Check against the real component, solder joints, screw head and washer, enclosure and an unpowered USB cable. Keep the antenna slot free of wire and metal. The fitted width of 29.22 mm uses a prescribed arm displacement. Allow space to open the arms before installation.
- With the nominal 8.50 mm housings, the retainer spans 0.90–7.70 mm above the carrier. The underside of the roof is at 5.90 mm. The nominal 5.10 mm C1 leaves 0.80 mm, with 0.30 mm available for errors while preserving 0.50 mm. At exact seating the maximum mounted C1 height is 5.40 mm. Include stand-off and lean. Verify the shortest gap directly with power off. If it is below 0.50 mm anywhere, do not solder this assembly.
- The actual vertical gap equals the housing height minus the measured step down from its mouth to the frame top, minus roof thickness, minus the installed C1 height. The frame must stay in position. Check again after handling, after soldering and after any heat exposure.
- After the checks, remove the Pico. Tack opposite corners. Recheck alignment and finish in stages, allowing joints to cool. Stop on movement or softening. Check joints, continuity and isolation before applying power. Support both sockets when removing the Pico. No reflow, wave, vibration or RF qualification has been made.

## Changes and comparison

The 35.99 mm nominal distance from the USB stop to the start of each contact pad matches Revision A. Each pad starts 15.19 mm from the housing’s antenna end. Revision C uses 0.75 mm of designed interference per arm instead of 0.55 mm. It also uses a deeper frame, curved H1 relief and a widened right arm over the component. The C1 pocket has a 5.00 mm flat span along the arm and R1.20 mm transitions. The 1.76 mm USB stop leaves 0.18 mm to the PCB edge. The central cable recess preserves the 0.90 mm clearance to the cable zone.

| Fine nominal model, force relative to the same A side | Left grip | Right grip | Left spread | Right spread |
|---|---:|---:|---:|---:|
| Planar, variable thickness | 1.30 | 1.39 | 1.16 | 1.25 |
| 3D, free roll | 1.44 | 1.52 | 1.29 | 1.36 |

Grip is the resultant normal force on the outer pad at equilibrium. Spread is the force required to move the antenna end of one loose housing outwards by 0.50 mm from equilibrium. The USB end can move laterally. The comparison assumes the same material properties, rigid housings and frictionless contact. These results do not predict the pull-out force of a Pico. Local strain at the arm roots increased in the model. Check for permanent set and creep before accepting prints.

## Matched bench test

Bench_record_C_vs_A.csv is blank measurement space. This is a proposed check. The A mesh supplied in compressed form under Verification/Elastic3D is for comparison away from the Thin-Pod PCB. Revision A interferes with C1.

1. Use matched prints of A and C, the same filament lot and process, and like-for-like housings. Record temperature, instrument accuracy, print settings and measured widths. Compare before mounting the Pico or PCB. If reproducing A, use the A seating offset of 1.60 mm. For C use 0.80 mm.
2. Support the central frame without restraining the spring arms. Measure the force at each antenna end for a controlled outward movement of 0.50 mm per side from rest, allowing the USB ends to slide laterally. Unload and check spacing and recovery. Use matched arrangements for A and C.
3. Measure first slip lengthways towards the antenna end and separately through the thickness, pulling on the plastic body. Re-seat between tests. Use separate matched samples for destructive tests. Repeat after 24 hours with the headers fitted. The CSV provides three paired trials at each condition. Record new tests as additional rows if needed.
4. For each side, test and time, compare repeat measurements with the instrument uncertainty. A conservative screening pass requires the lowest C reading less its uncertainty to be at least the highest A reading plus its uncertainty. An overlap is inconclusive. Require no cracking, permanent set, slip in handling or loss of parallelism. Record the minimum clearance over C1 on the C assembly separately. Check the actual Pico mating force and installed security as separate properties.

## Files and coordinates

- CAD/Pico2W_DIL_C.scad is the editable source. Choose frame, coupon or shim and render in OpenSCAD before exporting. The other modes are inspection and analysis geometry. The supplied STLs and STEP files remain tied to the original parameters. After any change, repeat the clearance and retention checks. Do not adjust fit by scaling.
- CAD/Pico2W_DIL_C_frame.step shows the free retainer in the upright assembly orientation, base Z = 0. The STL is supplied upside down for printing. CAD/Pico2W_DIL_C_installed_reference.step adds two schematic socket bodies, their openings and 40 representative 0.43 × 0.60 × 3.20 mm tails. The loaded STEP uses nominal imposed deflection. It is a layout reference.
- CAD/Thin-Pod_A_with_socket_C_clearance.step includes the drilled carrier and bounding prisms for C1, J1 and R1–R3. Cylinders represent Ø6 fixing heads. These are clearance gauges. The nominal 3D checks also used the individual KiCad component STEP models separately.
- XY origin is at the centre of U1. Positive Y points to USB in the assembled view. The board top is Z = 0 in the assemblies. KiCad X = 110.89 + x, KiCad Y = 92.53 − y. The faceted STEP profiles follow the nominal OpenSCAD geometry.
- Verification holds the mesh and 3MF round-trip results, PCB outline and drill checks, STEP and pocket checks, independent model inputs and numerical results. All force ratios use C divided by A. SHA256SUMS.txt covers the other package files.

## References

[Thin-Pod logger PCB](https://github.com/Pealie/thin-pod-logger/blob/dd0e2cdac2445f4b6a46db13131017b0b6365272/hardware/pico-2-w-carrier/thin-pod-logger.kicad_pcb) and [assembly notes](https://github.com/Pealie/thin-pod-logger/blob/dd0e2cdac2445f4b6a46db13131017b0b6365272/hardware/pico-2-w-carrier/README.md) · [Raspberry Pi Pico 2 W datasheet](https://datasheets.raspberrypi.com/picow/pico-2-w-datasheet.pdf) · [nominal example housing drawing, figure 4.2](https://manuals.plus/ae/3256803424063634) · [KiCad library models](https://github.com/KiCad/kicad-packages3D) · [KiCad library licence](https://www.kicad.org/libraries/license/).
