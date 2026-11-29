# Verification - Red Halo revision A

Checked October 21, 2026 using KiCad 9.0.2 and its bundled ngspice.

## Electrical topology and footprints

The schematic, PCB pads, and exported KiCad XML netlist match pin for pin.
U1: pin 1 GND; pin 2 and pin 6 TIMING; pin 3 OUT; pin 4 and pin 8 VCC;
pin 5 CTRL; pin 7 DISCH. R13 (100k) joins VCC to DISCH; R14 (680k)
joins DISCH to TIMING. C1 (1uF) joins TIMING to GND; C2 (10nF) bypasses
CTRL to GND. C3 (100nF) and C4 (10uF) bypass the protected VCC rail.

Q1 gate = OUT, source = GND, drain = DRAIN. R15 (100k) holds its gate
low if the timer output is undriven. Every LED branch is VCC -> 2.2k
resistor -> red LED anode -> LED cathode -> DRAIN. D13's anode connects
to battery positive and its cathode to VCC. J2 connects battery negative
to GND. All LED cathodes share Q1, so their timing is synchronized.

Standard KiCad footprints were checked against manufacturer packages:
TLC555IDR = 8-pin SOIC, 3.9x4.9 mm, 1.27 mm pitch; 2N7002 = SOT-23
with gate 1/source 2/drain 3; SD103AW-7-F = SOD-123; APT2012EC =
2.0x1.25 mm 0805 LED. SS14 in SMA and SD103AWS in SOD-323 do NOT fit D13.
The project includes the original standard footprints and local symbols.

## Layout and manufacture

ERC: 0 errors / 0 warnings. DRC: 0 errors / 0 warnings.
Unconnected items: 0. Schematic parity issues: 0. No exclusions were used.
36 PCB footprints include 34 purchased SMD parts and two bare battery pads.
All 77 pads are SMD with zero drill sizes, only on F.Cu. All 473 track
segments are on F.Cu. Zero vias, zero through-hole pads, zero copper zones.
Minimum track width is 0.25 mm; design clearance is 0.15 mm. The LED
centers form a 32 mm-radius ring at equal 30-degree angular intervals.
The outside board profile is a 100 mm circle with no internal holes.

Gerbers were exported from the checked board. File structure, millimeter
units, end-of-file commands, and top copper layer designation were checked.
The package contains one copper file, top mask, top legend, outline, and
optional stencil paste. It contains no bottom copper or drill file.
Native PCB, assembly, and schematic previews were rendered and inspected.
The optional default two-layer KiCad Gerber job is deliberately omitted;
the supplied fabrication notes specify a true single-sided stackup.

## Timing and component loading

Ideal astable calculation: t_on = ln(2)*(100k+680k)*1uF = 0.5407 s;
t_off = ln(2)*680k*1uF = 0.4713 s; f = 0.988 Hz; LED duty = 53.4%.
The MOSFET is on when the timer output is high.

At a 9.6 V battery, conservatively ignoring transistor voltage drop and
using a 0.2 V diode drop, 1.6 V red LED drop, and -1% resistor tolerance:
I_LED <= (9.6-0.2-1.6)/2178 = 3.58 mA. Resistor dissipation is below
0.03 W, comfortably within a 0.125 W 0805 rating. Twelve branches draw
less than 43 mA. With 5.3 ohm MOSFET on-resistance, its conduction loss
is below 10 mW. Timer supply, 25 V capacitors, MOSFET gate/drain, and
40 V protection diode all have voltage margin over a fresh 9.6 V battery.

## Behavioral transient simulation

The 555 model uses a hysteretic discharge switch at 1/3 and 2/3 VCC,
finite 20 ohm discharge resistance, rail-level output, and a 300uA
quiescent-current approximation. It is not TI's transistor-level model.
Q1 is represented by a voltage-controlled switch with 5.3 ohm on-resistance.
The protection diode uses manufacturer SD103AW model parameters. LEDs
use a representative red LED diode model, not a Kingbright measured model.
The simulation includes 10uF and 100nF supply decoupling, all 12 resistor
and LED branches, the gate pulldown, and the complete timing network.

Each run lasts 12 seconds. Oscillation, LED current limits, and identical
branch waveforms are asserted. Timing variations are illustrative, not an
exhaustive worst-case analysis of IC thresholds, temperature, battery
impedance, or the selected capacitor's DC-bias curve.

| Battery | Timing C | R scale | Frequency | LED on current | Result |
|---|---|---|---|---|---|
| 6 V | 1.00 uF | 1 | 1.024 Hz | 1.63 mA | PASS |
| 7.5 V | 1.00 uF | 1 | 1.019 Hz | 2.28 mA | PASS |
| 9 V | 1.00 uF | 1 | 1.014 Hz | 2.93 mA | PASS |
| 9.6 V | 1.00 uF | 1 | 1.013 Hz | 3.19 mA | PASS |
| 9 V | 0.70 uF | 0.99 | 1.467 Hz | 2.93 mA | PASS |
| 9 V | 1.20 uF | 1.01 | 0.838 Hz | 2.93 mA | PASS |

Raw transient samples, simulation results, netlist, structural assertions,
ERC, and DRC reports are in this folder. RedHalo_behavioral.cir can be
opened in ngspice. rerun_simulation.py uses the installed KiCad ngspice
library and recreates the numerical checks on this computer.

## Remaining physical validation

No physical prototype has been fabricated or powered. These checks establish
digital connectivity, manufacturability against the chosen rules, and
expected behavior under the stated models. They do not certify physical
operation, solder quality, LED brightness, or battery life. The README's
first-power-up checks are still required on an assembled prototype.

## Manufacturer references

- TI TLC555: https://www.ti.com/lit/ds/symlink/tlc555.pdf
- Nexperia 2N7002: https://assets.nexperia.com/documents/data-sheet/2N7002.pdf
- Diodes SD103AW: https://www.diodes.com/datasheet/download/SD103AW.pdf
- Protection diode model: https://www.diodes.com/spice/download/450/SD103AW.spice.txt
- Kingbright APT2012EC: https://www.kingbrightusa.com/images/catalog/spec/APT2012EC.pdf
- Murata bulk capacitor: https://search.murata.co.jp/Ceramy/image/img/A01X/G101/ENG/GRM31CR71E106KA12-01CA.pdf
