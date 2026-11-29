# RedHalo

### Twelve lights. One beat.

RedHalo is a circular LED board built around a simple idea: create a synchronized visual rhythm with an entirely hardware-driven circuit. Twelve red LEDs share a TLC555 timing stage and a transistor driver, bringing analog timing, power budgeting, and PCB layout together on a single copper layer.

**12 LEDs** · **100 mm diameter** · **1 copper layer** · **Approximately 1 Hz**

![RedHalo component assembly visualization](assets/Board_assembled.png)

*Assembly visualization derived from the PCB geometry.*

[Circuit](#the-circuit) · [Board design](#designed-for-one-copper-layer) · [Simulation](#verifying-the-rhythm) · [Hardware files](#explore-the-design)

## The circuit

A TLC555 astable oscillator sets the rhythm. Its output drives a 2N7002 MOSFET, switching all twelve LEDs together. Each LED has its own current-limiting resistor, while a Schottky diode provides input reverse-polarity protection.

The nominal timing network uses **100 kΩ**, **680 kΩ**, and **1 µF**, giving an RC estimate of approximately **0.99 Hz**. An external 9 V battery supplies the circuit; no microcontroller or firmware is required.

![RedHalo electrical schematic](assets/Schematic.png)

## Designed for one copper layer

The layout places the LED ring around the perimeter and the timing and driver circuitry near the center. All components mount on the front side, and the routing uses **no vias, through-hole parts, drilled holes, or wire jumpers**.

![Single-layer PCB layout](assets/PCB.png)

The design includes editable KiCad schematics and PCB files, local symbol and footprint libraries, a bill of materials, placement data, and manufacturing layers.

## Verifying the rhythm

![Timer voltage and LED-current waveforms](assets/timer-waveforms.png)

At a simulated **9 V input**, the oscillator runs at approximately **1.01 Hz**, with **2.93 mA per LED** while illuminated. The timing capacitor and output waveforms show the repeated charge-discharge cycle that produces the synchronized flash.

![Frequency and LED-current response across battery voltage](assets/supply-sweep.png)

Behavioral transient simulations cover **6, 7.5, 9, and 9.6 V**, along with two timing-component variation cases. All six cases pass the stored waveform and current checks. KiCad verification reports **zero ERC errors**, **zero DRC errors**, and **zero unconnected items**.

The electrical results are from behavioral simulation. Physical assembly and bench measurements are the next validation stage; the [assembly guide](docs/assembly-and-validation.md) includes component orientation, power connections, and first-power-up checks.

## Explore the design

| Resource | Contents |
| --- | --- |
| [KiCad project](RedHalo.kicad_pro) | Editable schematic and PCB |
| [Bill of materials](BOM.csv) | Component values, packages, and suggested parts |
| [Assembly drawing](assets/Assembly.svg) | Component references and polarity |
| [Manufacturing layers](manufacturing) | Single-sided Gerber files and fabrication notes |
| [Fabrication ZIP](RedHalo_Gerbers.zip) | Packaged Gerber files for download |
| [Verification](verification) | Circuit model, simulation data, ERC, DRC, and structural checks |
| [Figure generation](analysis/reproduce.py) | Rebuilds the waveform and supply-sweep plots |

Open `RedHalo.kicad_pro` in KiCad 9 or newer. To rebuild the figures:

```powershell
git clone https://github.com/FatihBerkeInan/redhalo.git
cd redhalo
python -m pip install -r requirements-figures.txt
python analysis/reproduce.py
```

To rerun the circuit simulation, use `python verification/rerun_simulation.py` with ngspice installed. The script accepts `NGSPICE_LIBRARY` for a custom library location and uses the standard Windows KiCad 9 installation by default.

## Creator

Fatih B. Inan

[Research profile](https://scholar.google.com/citations?user=NAZg13cAAAAJ) · [finan3@gatech.edu](mailto:finan3@gatech.edu)
