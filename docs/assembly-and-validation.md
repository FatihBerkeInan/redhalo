# Red Halo - synchronized red LED decoration

KiCad 9 project, revision A, October 21, 2026.

12 red 0805 LEDs form a circular ring on a 100 mm round PCB. A TLC555
timer and a 2N7002 transistor flash all LEDs together, approximately once
per second. There is no microcontroller and no firmware.

The physical board has one copper layer, all components on the front,
and no vias, drilled holes, through-hole parts, or wire jumpers.
Most components are 0805; the bulk capacitor is 1206, the timer SOIC-8,
the transistor SOT-23, and the protection diode SOD-123.

## Open and order

Open `RedHalo.kicad_pro` in KiCad 9 or newer. Both the schematic and PCB
are editable. Symbol and footprint libraries are included locally.
`RedHalo_Gerbers.zip` is the fabrication package. Order a SINGLE-SIDED
board using the instructions in `../manufacturing/FABRICATION_NOTES.txt`.
The unused B.Cu layer in KiCad is an editor-format requirement; it is not
part of the manufactured board. Only F.Cu contains copper.

`BOM.csv` lists purchased parts and suggested part numbers.
`placement.csv` lists top-side SMD component placement in KiCad's standard
coordinate convention (Y is negative relative to the editor display).
J1 and J2 are bare wire solder pads, not purchased connectors.
`../assets/Assembly.svg` shows actual component references and polarity.
`../assets/Board_assembled.png` is an illustrative assembly view derived
from actual PCB coordinates, not a photograph of a fabricated board.
The main project page combines previews, results, and useful file links.

## Assemble and connect the battery

1. Populate the front side using BOM.csv and ../assets/Assembly.svg.
2. Install U1 with pin 1 at the footprint's pin-1 marker. Use TLC555IDR
   in the specified SOIC-8 package; do not substitute a DIP or TSSOP part.
3. Q1 is 2N7002: pin 1 = gate, pin 2 = source, pin 3 = drain.
4. D1-D12: cathode/pad 1 faces toward the board center; anode/pad 2
   faces outward. Check the LED manufacturer's polarity marking.
5. D13: its cathode band faces VCC, the LEFT end at x=38.35 mm on the PCB.
   Specify SD103AW-7-F in SOD-123; the similar SD103AWS is a different size.
6. All four capacitors are nonpolar ceramic types. Use X7R and the
   specified voltage ratings; C1's effective capacitance affects timing.
7. Solder the external 9 V battery clip's red wire to J1 (+9V), and its
   black wire to J2 (BAT -). Add adhesive strain relief to the wires.

The battery clip and battery stay external. Disconnect the battery to
turn the board off. A series Schottky diode provides reverse-polarity
protection. This board does not charge a battery.

## Verification and practical limits

Final KiCad ERC: 0 errors, 0 warnings.
Final KiCad DRC: 0 errors, 0 warnings, 0 unconnected items.
Schematic-to-PCB parity: 0 differences. Independent pin-by-pin netlist
comparison passed. Structural checks confirm one used copper layer,
77 surface-mount pads, zero vias, and zero holes.

Behavioral ngspice transient simulations passed for battery inputs of
6, 7.5, 9, and 9.6 V, plus illustrative timing-component variations.
At 9 V, current is about 3 mA per LED when on; all 12 share one driver.
The nominal RC calculation gives 0.99 Hz, with about 0.54 s on and
0.47 s off. Exact rate varies with capacitor tolerance and DC bias.
See ../verification/VERIFICATION.md and the raw reports for full detail.

The design has been checked digitally, but no physical PCB was fabricated
or powered during this work. Simulation uses an idealized 555 model and
switch approximation for the MOSFET; it is not proof of manufactured
operation. A first assembled prototype still needs the bench checks below.

## First prototype bench checks

Inspect solder joints and polarity before powering. If available, use
a 9 V bench supply with a 60 mA current limit for the first power-up.
All 12 LEDs should flash together at roughly 1 Hz. Typical total current
is about 35-40 mA while lit and below roughly 1 mA while off.
Measure U1 pin 8 relative to J2: it should be below battery voltage by
the protection diode drop. U1 pins 2 and 6 should ramp between about
one-third and two-thirds of that supply. U1 pin 3 and Q1's gate should
switch together; Q1's drain should fall near ground while LEDs are lit.
If an LED stays dark, check its polarity and its own 2.2k resistor first.
