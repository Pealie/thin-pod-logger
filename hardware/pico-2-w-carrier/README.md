# Thin-Pod logger carrier • Revision A

A socketed Raspberry Pi Pico 2 W measures the voltage across the AEM00941 evaluation board’s BATT terminals. The carrier replaces the logger breadboard and its jumpers. The harvester and 5 F supercapacitor stay on the external rig. The Pico takes power through its own micro-USB socket.

[Download the editable KiCad project ZIP](https://github.com/Pealie/thin-pod-logger/raw/refs/heads/main/hardware/pico-2-w-carrier/downloads/thin-pod-logger-rev-a-kicad.zip). Extract the whole ZIP and open `thin-pod-logger.kicad_pro` from the extracted folder. The separate fabrication ZIP contains the Gerber layers and drill data.

![Component side of the carrier](drawings/carrier-top.png)

| File | Purpose |
| --- | --- |
| [KiCad project](thin-pod-logger.kicad_pro) | Open the project from a local copy of this directory, including its libraries |
| [Schematic](thin-pod-logger.kicad_sch) · [PDF](drawings/schematic.pdf) | Circuit, module pins and component references |
| [PCB layout](thin-pod-logger.kicad_pcb) | Copper, drills, rounded outline and antenna opening |
| [Actual-size fit drawing](drawings/fit-check.pdf) | Print at 100% and check the scale bar before overlaying the Pico, sockets and terminal block |
| [Fabrication ZIP](fabrication/thin-pod-logger-rev-a-gerbers.zip) | Gerber layers and Excellon drills for the bare PCB |

## Board dimensions

The board measures **56 × 56 mm** over the finished outline. All four outer corners have a **3 mm radius** on Edge.Cuts. The four Ø3.2 mm mounting holes lie on a 47 × 47 mm square, with centres 4.5 mm from the adjacent outside edges. The open-ended antenna slot lies between the two rows of sockets. Its straight sides are 14.5 mm apart.

Specify a two-layer, 1.6 mm FR-4 board with 35 µm (1 oz) copper as a standard build. The fabrication ZIP includes the routed outline and separate plated and non-plated drills. Positive and negative input markings are on the component side.

## Wiring and expected readings

| Connection | Carrier net | Destination |
| --- | --- | --- |
| J1 pin 1, BATT+ | VBATT_SENSE | R1, then the ADC node |
| J1 pin 2, BATT− | GND | Divider return and Pico ground |
| Pico physical pin 31 | ADC0 | GP26, R1/R2 junction and C1 |
| Pico physical pin 33 | GND | AGND at the analogue input |

R1 is the 1.00 MΩ upper leg. R2 and R3 in series give the breadboard’s 660 kΩ lower leg. C1 connects directly between ADC0 and GND. Use the 0–6 V input range of the specified bench circuit. J1 is a voltage-sense input. VBUS, VSYS and 3V3 have no connection to BATT+.

| Quantity | Nominal value |
| --- | --- |
| ADC0 / VBATT | 0.397590 |
| VBATT / ADC0 for firmware | 2.515152 |
| ADC0 at 3.340 V / 6.000 V input | 1.328 V / 2.386 V |
| Divider current at 3.3 V / 6.0 V | 1.99 µA / 3.61 µA |
| Node resistance and settling | 397.6 kΩ Thévenin resistance, 39.8 ms time constant, about 0.24 s for six time constants |

## Assembly

| Ref. | Qty | Part and fit |
| --- | ---: | --- |
| U1 | 1 | Raspberry Pi Pico 2 W with two male 1 × 20 headers soldered underneath. Raspberry Pi also supplies the Pico 2 W with headers pre-fitted. |
| U1 sockets | 2 | Straight female 1 × 20, 2.54 mm pitch, for 0.64 mm square header pins. Row centres 17.78 mm. Choose solder tails that fit 1.00 mm finished holes. |
| J1 | 1 | Phoenix Contact MKDS 1,5/ 2-5,08, order no. 1715721. Two poles, 5.08 mm pitch, horizontal wire entry. [Manufacturer drawing](https://www.phoenixcontact.com/en-gb/products/printed-circuit-board-terminal-mkds-15-2-508-1715721) |
| R1 | 1 | 1.00 MΩ, ±1%, axial metal film, DIN0207 body, 7.62 mm lead spacing |
| R2, R3 | 2 | 330 kΩ each, ±1%, same axial footprint as R1 |
| C1 | 1 | 100 nF non-polarised radial ceramic, 2.50 mm lead pitch, body up to 5.0 × 2.5 mm. C0G if available in this size, or X7R. |
| H1–H4 | 4 | 3.2 mm non-plated mounting holes for M3 fixings. Nylon standoffs keep hardware clear of the antenna and solder joints. |

Fit R1–R3 and C1 first. Align both sockets with a loose header jig before soldering all forty pins. Fit J1 with its wire openings towards the marked board edge. Align the Pico’s USB end with the USB legend and its antenna with the cut-out. Keep wiring, metal fixings and the enclosure clear of the antenna opening. [Pico 2 W mechanical drawing and antenna guidance, §§2.1–2.2.1](https://datasheets.raspberrypi.com/picow/pico-2-w-datasheet.pdf)

## Optional 3D-printed DIL socket frame

The [Revision C frame](socket-rev-c/) holds two 1 × 20 female headers at 17.78 mm row spacing for assembly on this Revision A PCB. The tails solder directly to the board. The metal contacts retain the removable Pico.

[Complete Revision C package](https://github.com/Pealie/thin-pod-logger/raw/refs/heads/main/hardware/pico-2-w-carrier/downloads/Pico2W_DIL_C.zip) · [Print and assembly guide](socket-rev-c/Pico2W_DIL_C_guide.pdf) · [Fit coupon](socket-rev-c/Print/01_Fit_coupon_C.stl) · [3MF print plate](socket-rev-c/Print/Pico2W_DIL_C_plate.3mf) · [Editable CAD](socket-rev-c/CAD/) · [Verification records](socket-rev-c/Verification/)

![Revision C frame in print orientation on the left and fitted with both socket strips on the right](drawings/Pico2W_DIL_C_preview.png)

**Prototype status.** CAD checks give 0.80 mm nominal clearance above C1. Print the coupon first, then the frame with the recess facing up. Turn the frame over for installation so the recess faces C1. Before soldering, verify at least 0.50 mm clearance above the installed capacitor and free entry of all 40 tails. The retention results are simulations. The [bench record](socket-rev-c/Bench_record_C_vs_A.csv) is blank pending physical tests.

## Design verification

KiCad 9.0.2 checked a fresh copy of the project and its local libraries. Electrical rules reported zero errors and warnings. PCB design rules reported zero violations, zero unconnected pads and zero schematic-parity issues. A separate comparison against the documented breadboard circuit matched all four named nets and the 31 unused Pico header pins in both the schematic and the PCB.

The fabrication ZIP was checked against the board, including the closed profile with four tangent R3 arcs, the antenna opening, 50 plated holes and four Ø3.2 mm non-plated holes. The ZIP contains seven Gerbers, two drill files and the Gerber job file. Its SHA-256 is `7d0def29db00a5d7f82c8c3ea6dd8d19e5f000a164ce723db35e7bbd43fdc0b2`. Fit and powered measurements await the first assembled board.

To reproduce the KiCad checks, run these commands in the project directory with the standard KiCad symbol and footprint libraries installed.

```sh
kicad-cli sch erc --severity-all --exit-code-violations thin-pod-logger.kicad_sch
kicad-cli pcb drc --severity-all --all-track-errors --schematic-parity --exit-code-violations thin-pod-logger.kicad_pcb
```

## First-article checks

1. **Check the unpowered carrier.** Remove the Pico and disconnect J1 from the rig. Measure J1.1 to socket pin 31 (about 1 MΩ), pin 31 to J1.2 (about 660 kΩ after C1 settles) and J1.2 to pin 33 (continuity). Check for solder bridges between the two J1 terminals. Confirm polarity before attaching a charged supercapacitor.
2. **Check a known voltage.** Install the Pico, power it over USB, then connect a current-limited source of about 3.3 V to J1. Compare the ADC-derived voltage with a DMM directly across J1. A 10 MΩ meter placed on ADC0 loads this high-impedance divider and reads about 3.8% low. Disconnect the sense input before removing USB power.
3. **Check the assembled logger.** Repeat at a second known voltage in the intended operating range. Record the applied voltage, raw reading and reconstructed voltage. The repository’s bench target is within ±2% of the DMM. With a working telemetry image, record ten minutes at the nominal five-second cadence and check for missing records. A PCB bench result should identify this revision and the Pico firmware used.

A short MicroPython REPL reading isolates the PCB measurement from Wi-Fi and the TCP server. The repository copy of `pico/main.py` has a duplicated `try` statement and missing indentation, so a clean checkout cannot run that server as supplied. The following check uses the nominal ADC reference.

```python
from machine import ADC, Pin
from time import sleep_ms

adc = ADC(Pin(26))
sleep_ms(250)
samples = []
for _ in range(32):
    samples.append(adc.read_u16())
    sleep_ms(5)

v_adc = (sum(samples) / len(samples)) * 3.3 / 65535
print("ADC0 %.3f V, VBATT %.3f V" % (v_adc, v_adc * 1660 / 660))
```

The [breadboard report](../../docs/thin_pod_telemetry_l_10_report_markdown_draft.md) records 3.303 V against a 3.340 V DMM reading. That comparison predates the carrier. Resistor tolerances, ADC reference error and leakage all matter at this source impedance.

## Library attribution

The socket footprint is derived from the KiCad Libraries project’s `Module:RaspberryPi_Pico_Common_THT`. Local changes replace the antenna rule area and adapt the socket silkscreen to the routed opening. The adapted library footprint is distributed under CC BY-SA 4.0 with KiCad’s design exception. [Upstream footprint](https://gitlab.com/kicad/libraries/kicad-footprints/-/blob/9.0.2/Module.pretty/RaspberryPi_Pico_Common_THT.kicad_mod) · [KiCad library licence](https://www.kicad.org/libraries/license/)
