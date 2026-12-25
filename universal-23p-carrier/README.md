<div align="center">

# Seeed Studio XIAO Universal 23-Pin Solderless Carrier

**One compact `54 × 46 mm` carrier PCB for the entire Seeed Studio XIAO family — Standard (14P), Sense (14P), and Plus (23P) — with zero soldering on the XIAO module.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../LICENSE)
[![PCB Size](https://img.shields.io/badge/PCB-54%20%C3%97%2046%20mm%20%C2%B7%202--Layer-2f363d.svg)](#pcb-fabrication-jlcpcb)
[![XIAO Support](https://img.shields.io/badge/XIAO-Standard%20%7C%20Sense%20%7C%20Plus-2ea44f.svg)](#key-features)
[![Hand Solder](https://img.shields.io/badge/Packages-%E2%89%A5%200603%20Hand--Solder-f59e0b.svg)](#hand-soldering-guide)
[![Enclosure](https://img.shields.io/badge/Enclosure-Support--Free%20PLA-6366f1.svg)](#3d-printed-enclosure-optional)

[← XIAO Hardware Lab](../README.md) · **English** | [简体中文](README_zh.md)

<br/>

<img src="assets/photos/hero-board-overview.jpg" alt="Assembled XIAO Universal 23-Pin Carrier with XIAO nRF54LM20A Plus (23P)" width="90%" />

</div>

---

Snap a bare **Seeed Studio XIAO** board straight down into 23 spring-clip contacts and break out every pin — including the dense `1.27 mm` Plus castellated edges — to standard `2.54 mm` headers, `4×` parallel I2C ports, a high-capacity `5V / 3V3 / GND` power bus, and an onboard LiPo charger + `5 V` boost + dedicated `3.3 V` sensor LDO.

## Hardware Showcase

<table>
  <tr>
    <td width="50%" align="center">
      <img src="assets/photos/xiao-plus-23p-top.jpg" alt="XIAO nRF54LM20A Plus 23P mounted on carrier" width="100%" /><br/>
      <sub><b>XIAO nRF54LM20A Plus (23-Pin)</b> — all 23 outer &amp; side castellated pads engaged</sub>
    </td>
    <td width="50%" align="center">
      <img src="assets/photos/xiao-standard-14p-top.jpg" alt="XIAO MG24 Standard 14P mounted on carrier" width="100%" /><br/>
      <sub><b>XIAO MG24 (Standard 14-Pin)</b> — 14 outer pads engaged; extra clips rest on FR-4 edge</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="assets/photos/spring-clips-macro.jpg" alt="Macro view of 0.35mm U-bend half-hole spring clips and power circuitry" width="100%" /><br/>
      <sub><b>23× 0.35 mm U-Bend Spring Clips</b> — plated round solder holes, open oval flex slots &amp; ≥ 0603 power circuitry</sub>
    </td>
    <td width="50%" align="center">
      <img src="assets/photos/demo-live-setup.jpg" alt="Live bench test with XIAO ESP32-C5, LiPo battery, I2C sensor, display, and USB-C charging" width="100%" /><br/>
      <sub><b>Live Bench Test (XIAO ESP32-C5)</b> — 1000 mAh LiPo, I2C sensor, 2.01" display &amp; USB-C charging</sub>
    </td>
  </tr>
</table>

### Optional Support-Free 3D-Printed Enclosure

Stacks a `2.01"` rounded display module (`40 × 50 × 10.8 mm`, nearly flush via a `0.45 mm` front rim) and a `1000 mAh` LiPo pouch battery (`45 × 39 × 6 mm`) behind the PCB with an optional removable top sensor cap (`20.5 mm` clear height above the PCB top surface and a `5 × 4` Grove-compatible `M2.5` mounting grid). Uses horizontal flex-arm PCB latches and open-edged wire slots on both front and rear edges so pre-wired harnesses slide in sideways without unplugging.

<table>
  <tr>
    <td width="33%" align="center">
      <img src="assets/renders/enclosure-pcb-side.png" alt="Enclosure PCB side render" width="100%" /><br/>
      <sub>PCB Side (Flex Latches &amp; Open Slots)</sub>
    </td>
    <td width="33%" align="center">
      <img src="assets/renders/enclosure-screen-side.png" alt="Enclosure display side render" width="100%" /><br/>
      <sub>Display Side (0.45 mm Flush Rim)</sub>
    </td>
    <td width="33%" align="center">
      <img src="assets/renders/enclosure-with-sensor-cap.png" alt="Enclosure with removable sensor cap" width="100%" /><br/>
      <sub>With 20.5 mm Sensor Cap</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" align="center">
      <img src="assets/renders/enclosure-cutaway.png" alt="Enclosure internal stack cutaway" width="100%" /><br/>
      <sub>Bare Body Cutaway</sub>
    </td>
    <td width="33%" align="center">
      <img src="assets/renders/enclosure-cap-cutaway.png" alt="Enclosure with sensor cap cutaway" width="100%" /><br/>
      <sub>Full Stack Cutaway</sub>
    </td>
    <td width="33%" align="center">
      <img src="assets/renders/enclosure-full-plate.png" alt="4-part support-free PLA print plate" width="100%" /><br/>
      <sub>4-Part Support-Free Plate</sub>
    </td>
  </tr>
</table>

---

## Key Features

- **Universal 23-Pin Solderless Socket** — Uses `23×` `0.35 mm` gold-plated U-bend half-hole spring-clip test pins (`13` left, `10` right). Bare XIAO boards press straight down flush onto the board:
  - **XIAO Plus (23P)**: all 23 castellated pads make contact.
  - **XIAO Standard / Sense (14P)**: all 14 outer pads make contact; the remaining 9 spring clips rest cleanly against the insulated FR-4 edge.
- **Generous `2.54 mm` Breakout & Sensor Hub**
  - **Left Breakout**: Dual-row `D0–D6` (`2×7`) + Plus extension `D11–D16` (`1×6`).
  - **Right Breakout**: Dual-row `5V, GND, XIAO_3V3, D10–D7` (`2×7`) + Plus extension `5V, GND, 3V3, D17–D19` (`1×6`).
  - **4× Parallel I2C Headers (`H_I2C1–H_I2C4`)**: Uniform pinout `3V3 | GND | D5 (SCL) | D4 (SDA)` with onboard `4.7 kΩ` pull-ups (`R8, R9`).
  - **Dedicated Power Bus (`H_5V, H_3V3, H_GND`)**: `3×5` header block giving `8× 5V`, `12× 3.3V`, and `12× GND` connections board-wide.
- **Onboard LiPo Power, Boost & Isolated Sensor Rail**
  - **Reverse-Polarity Protection**: Horizontal `JST PH 2.0 2P` battery socket (`CN_BAT`) with `AO3401A` P-MOS protection (`Q1`) and slide power switch (`SW1`).
  - **Charge & `5 V` Boost (`U1` TP5400)**: ~550 mA LiPo charging (`R1 + R2 = 2 kΩ`) and regulated `5.0 V` boost via `6.8 µH` inductor (`L1`) and `SS34` Schottky diode (`D1`).
  - **Isolated `CHG 5V` USB-C (`USB1`)**: Wide-pitch 6-pin charging port with `5.1 kΩ` `CC1/CC2` pulldowns (`R6, R7`) and `SS34` anti-backflow diode (`D2`).
  - **Standalone `3.3 V` Sensor LDO (`U2` AMS1117-3.3)**: Supplies external `3V3` headers and I2C sensors independently from the XIAO's internal regulator (`XIAO_3V3`).
- **100% Hand-Solderable Layout** — Every passive and LED is `0603` (imperial) or larger; `USB1` uses wide-pitch 6P leads; all ICs (`ESOP-8`, `SOT-223`, `SOT-23-3`) and diodes (`SMA`) have exposed leads.

### Power Architecture & USB-C Port Roles

```mermaid
flowchart LR
    BAT["LiPo 3.7V<br/>(CN_BAT PH2.0)"] --> Q1["AO3401A<br/>Reverse Prot."]
    Q1 --> SW1["SW1<br/>ON / OFF"]
    SW1 --> L1["6.8uH L1 +<br/>TP5400 Boost"]
    USB1["Carrier USB1<br/>(TYPE-C 6P)"] --> D2["SS34 D2<br/>Anti-Backflow"]
    D2 --> V5["5V Bus<br/>(H_5V & XIAO 5V)"]
    USB1 --> U1CHG["TP5400<br/>Charger (~550mA)"]
    U1CHG --> BAT
    L1 --> D1["SS34 D1"]
    D1 --> V5
    V5 --> U2["AMS1117-3.3<br/>Sensor LDO"]
    U2 --> V33["External 3V3<br/>(H_3V3 & I2C x4)"]
```

| Port | Purpose | Battery Charging? |
| :--- | :--- | :--- |
| **XIAO Top USB-C** | Firmware flashing, USB data & serial monitor | Charges only a battery soldered directly to XIAO's back pads |
| **Carrier Bottom `USB1`** | LiPo battery charging (`CHG` red / `FULL` blue) & high-current external `5V / 3.3V` power | Yes — charges the `CN_BAT` battery even when `SW1` is `OFF` |

<div align="center">
  <br/>
  <img src="assets/photos/demo-powered-leds.jpg" alt="Powered carrier showing CHG red and PWR blue LEDs while charging CN_BAT" width="48%" /><br/>
  <sub>Live status indicators: <code>CHG</code> (red) and <code>PWR</code> (blue) lit while charging the <code>CN_BAT</code> battery and powering external headers.</sub>
</div>

---

## Specifications

| Parameter | Value |
| :--- | :--- |
| **Board Dimensions** | `54.0 × 46.0 mm` (`R = 2.0 mm` corners, `4× M2.5` GND mounting holes) |
| **Stackup** | `2-layer` FR-4, `1.6 mm` thickness, `1 oz` copper |
| **Spring-Clip Footprint** | `23×` `0.50 mm` outer round solder holes + `0.50 × 1.50 mm` inner plated oval slots (`G85`) |
| **Expansion Headers** | `2.54 mm` pitch straight male headers (`4× 1×7P`, `2× 1×6P`, `4× 1×4P`, `3× 1×5P`) |
| **Battery Input** | Single-cell `3.7 V` LiPo via horizontal `JST PH 2.0 2P` (`CN_BAT`: left `+`, right `-`) |
| **Charging Input** | `5 V` USB-C (`USB1`, power-only `TYPE-C 6P`) |
| **Smallest SMD Package** | `0603` (imperial) resistors, capacitors, and LEDs |
| **Optional Enclosure** | `64.0 × 60.0 × 28.0 mm` bare (`46.2 mm` with `20.5 mm`-clearance sensor cap), two-tone support-free PLA, horizontal flex-arm PCB latches, open-edged wire channels (`0.4 mm` nozzle, `0.2 mm` layer) |

---

## PCB Layout & Schematic

<div align="center">
  <img src="assets/diagrams/pcb-top-preview.png" alt="PCB Top Layer Preview" width="85%" />
</div>

<details>
<summary><b>Click to expand full schematic preview</b></summary>
<br/>
<div align="center">
  <img src="assets/diagrams/schematic.png" alt="XIAO Universal 23P Carrier Schematic" width="100%" />
</div>
<p align="center">Vector PDF: <a href="hardware/docs/Schematic_XIAO_Universal_23P_Carrier.pdf">Schematic_XIAO_Universal_23P_Carrier.pdf</a></p>
</details>

---

## Bill of Materials (BOM)

Downloadable files: [BOM_XIAO_Universal_23P_Carrier.xlsx](hardware/fabrication/BOM_XIAO_Universal_23P_Carrier.xlsx) · [BOM_XIAO_Universal_23P_Carrier.csv](hardware/fabrication/BOM_XIAO_Universal_23P_Carrier.csv)

| # | Designator | Value / MPN | Package | Qty | LCSC # |
| :-: | :--- | :--- | :--- | :-: | :--- |
| 1 | `C1–C10` | `10 µF` (`CL10A106KP8NNNC`) | `0603` | 10 | `C19702` |
| 2 | `C11–C14` | `100 nF` (`CC0603KRX7R9BB104`) | `0603` | 4 | `C14663` |
| 3 | `CN_BAT` | `WAFER-PH2.0-2PWB` (horizontal SMD) | `PH2.0-2P` | 1 | `C3029440` |
| 4 | `D1, D2` | `SS34` Schottky diode | `SMA` | 2 | `C8678` |
| 5 | `H_3V3, H_5V, H_GND` | `PZ2.54-1x5PZZ-L11.5` | `2.54 mm 1×5P` | 3 | `C54876670` |
| 6 | `H_I2C1–H_I2C4` | `PZ2.54-1x4PZZ-L11.5` | `2.54 mm 1×4P` | 4 | `C54876669` |
| 7 | `H_L1, H_L2, H_R1, H_R2` | `PZ2.54-1x7PZZ-L11.5` | `2.54 mm 1×7P` | 4 | `C54876672` |
| 8 | `H_LP, H_RP` | `PZ2.54-1x6PZZ-L11.5` | `2.54 mm 1×6P` | 2 | `C54876671` |
| 9 | `L1` | `6.8 µH` (`FXL0420-6R8-M`) | `4.4 × 4.2 mm` | 1 | `C177241` |
| 10 | `LED1` | Red LED (`KT-0603R`, `CHG`) | `0603` | 1 | `C2286` |
| 11 | `LED2, LED3` | Blue LED (`KT-0603B`, `FULL / PWR`) | `0603` | 2 | `C2288` |
| 12 | `Q1` | `AO3401A` P-MOSFET | `SOT-23-3` | 1 | `C15127` |
| 13 | `R1–R5` | `1 kΩ` (`0603WAF1001T5E`) | `0603` | 5 | `C21190` |
| 14 | `R6, R7` | `5.1 kΩ` (`0603WAF5101T5E`) | `0603` | 2 | `C23186` |
| 15 | `R8, R9` | `4.7 kΩ` (`0603WAF4701T5E`) | `0603` | 2 | `C23162` |
| 16 | `SW1` | `MSK12C02` side slide switch | `SMD+TH` | 1 | `C431540` |
| 17 | `U1` | `TP5400` charger + 5 V boost | `ESOP-8` | 1 | `C2891434` |
| 18 | `U2` | `AMS1117-3.3` LDO | `SOT-223` | 1 | `C6186` |
| 19 | `USB1` | `TYPE-C 6P` power-only receptacle | `SMD+TH` | 1 | `C456012` |

### External & Optional Hardware

| Item | Spec | Qty / Build | Notes |
| :--- | :--- | :-: | :--- |
| **Half-Hole Spring-Clip Test Pins** | `0.35 mm` gold-plated U-bend wire | `23 pcs` | Excluded from LCSC BOM (`J_XIAO_L / J_XIAO_R`) |
| **LiPo Battery** *(optional)* | `3.7 V`, `JST PH 2.0 2P` plug | `1` | Enclosure bay fits `45 × 39 × 6 mm` (e.g. `1000 mAh`) |
| **Rounded Display Module** *(optional)* | `2.01"` pre-housed (`40 × 50 × 10.8 mm`) | `1` | Fits optional enclosure cradle |

---

## Build Guide

### PCB Fabrication (JLCPCB)

Upload [Gerber_XIAO_Universal_23P_Carrier.zip](hardware/fabrication/Gerber_XIAO_Universal_23P_Carrier.zip) with these settings for low-cost hand-soldered prototypes:

- **Dimensions / Layers**: `54.0 × 46.0 mm`, `2 layers`, `1.6 mm` FR-4, `1 oz` copper
- **Finish**: Matte Black solder mask, White silkscreen, **HASL (leaded)** for easy hand soldering (or **ENIG** for maximum contact durability in production)
- **Drills & Slots**: Minimum via drill `0.30 mm` (free tier). The `23×` interior `0.50 × 1.50 mm` oval slots use standard Excellon `G85` plated routing — leave **Castellated Holes** (`No`) and **Plated Square Slots** (`No`) unchecked.
- **Assembly / Stencil**: Optional (`No` for 5-piece hand soldering; if ordering SMT assembly, use **Top Side** with the CSV BOM and Pick-and-Place files in `hardware/fabrication/`).

### Hand-Soldering Guide

Open the interactive placement map [Soldering_Placement_Guide.html](hardware/docs/Soldering_Placement_Guide.html) in any browser to highlight every LCSC bag on the board and check off progress (`localStorage` persisted).

| Part(s) | Orientation / Key Check (Top View, `USB1` at Bottom) |
| :--- | :--- |
| `C5–C10` vs. `C13, C14` | In the middle row of 8× `0603` caps, **4th (`C13`) and 8th (`C14`) are `100 nF` (`C14663`)**; the other 6 are `10 µF` (`C19702`). |
| `LED1, LED2, LED3` | Green front mark / rear green arrow tip (**cathode `-`**) faces **LEFT (`←`)**. Keep iron `≤ 300 °C`, `< 3 s` per pad. |
| `D1, D2` (`SS34`) | White/silver cathode stripe faces **LEFT (`←`)**. |
| `U1` (`TP5400`) | Pin 1 dot sits at **bottom-left (`↙`)**. Solder the center exposed thermal pad (`GND`). |
| `U2` (`AMS1117-3.3`) | Large metal tab (Pin 4, `3V3`) faces **UP (`↑`)**. |
| `CN_BAT` (`PH2.0-2P`) | Plug opening faces **DOWN (`↓`)**; **left pin is `BAT+`**, **right pin is `GND-`**. Verify battery harness polarity before plugging in. |
| `L1` (`6.8 µH`) | Non-polarized. |

### Installing the `23×` `0.35 mm` U-Bend Spring-Clip Pins

Install the spring clips **before** soldering the tall `2.54 mm` outer pin headers:

1. **Insert from the bottom side of the PCB**: keep the U-bend loop intact and flush against the bottom face.
2. **Match both legs**: the **short straight leg** enters the outer `0.50 mm` round hole; the **long angled leg** passes up through the inner `0.50 × 1.50 mm` oval slot with its smooth knee facing **inward** toward the XIAO bay and its angled tip flaring **outward** as a lead-in ramp.
3. **Hold flat and solder the outer round holes only**: tape the U-bend bottoms flat from the underside, flip to the top side, and solder **only the outer round holes**. Keep the inner oval slots completely free of solder so the spring legs stay flexible.

### 3D-Printed Enclosure (Optional)

- Full 4-part plate (with removable sensor cap): [xiao_enclosure_full_4part_plate.3mf](enclosure/out/xiao_enclosure_full_4part_plate.3mf) or [xiao_enclosure_full_4part_plate.step](enclosure/out/xiao_enclosure_full_4part_plate.step)
- Core 3-part plate (bare body without cap): [xiao_enclosure_plate.3mf](enclosure/out/xiao_enclosure_plate.3mf) or [xiao_enclosure_plate.step](enclosure/out/xiao_enclosure_plate.step)
- Standalone parts: [xiao_top_frame.3mf](enclosure/out/xiao_top_frame.3mf) / [STEP](enclosure/out/xiao_top_frame.step) and [xiao_sensor_cap.3mf](enclosure/out/xiao_sensor_cap.3mf) / [STEP](enclosure/out/xiao_sensor_cap.step)
- Recommended settings: **PLA**, `0.4 mm` nozzle, `0.2 mm` layer height, **no supports required**, `15–20%` gyroid infill.
- Parametric source: [enclosure/src/enclosure.py](enclosure/src/enclosure.py) (adjustable display, battery, seam clearance, snap depth, and cap headroom parameters).
- Utility checks & renders: `enclosure/src/check_interference.py` (pairwise interference, 6-DOF stack-up & wire-corridor check), `enclosure/src/render_preview.py`, and `enclosure/src/render_cap.py` (Blender studio renders).

---

## Repository Structure

```text
.
├── assets/
│   ├── diagrams/
│   │   ├── pcb-top-preview.png
│   │   └── schematic.png
│   ├── photos/
│   │   ├── demo-live-setup.jpg
│   │   ├── demo-powered-leds.jpg
│   │   ├── hero-board-overview.jpg
│   │   ├── spring-clips-macro.jpg
│   │   ├── xiao-plus-23p-top.jpg
│   │   └── xiao-standard-14p-top.jpg
│   └── renders/
│       ├── enclosure-cap-cutaway.png
│       ├── enclosure-cutaway.png
│       ├── enclosure-full-plate.png
│       ├── enclosure-pcb-side.png
│       ├── enclosure-print-plate.png
│       ├── enclosure-screen-side.png
│       └── enclosure-with-sensor-cap.png
├── enclosure/
│   ├── out/
│   │   ├── xiao_enclosure_full_4part_plate.{3mf,step}
│   │   ├── xiao_enclosure_plate.{3mf,step}
│   │   ├── xiao_sensor_cap.{3mf,step}
│   │   └── xiao_top_frame.{3mf,step}
│   └── src/
│       ├── check_interference.py
│       ├── enclosure.py
│       ├── inspect_pcb.py
│       ├── render_cap.py
│       └── render_preview.py
├── hardware/
│   ├── docs/
│   │   ├── PCB_3D_XIAO_Universal_23P_Carrier.step
│   │   ├── PCB_Assembly_Guide.pdf
│   │   ├── Schematic_XIAO_Universal_23P_Carrier.pdf
│   │   ├── Soldering_Placement_Guide.html
│   │   └── pcb_pdfs/
│   ├── fabrication/
│   │   ├── BOM_XIAO_Universal_23P_Carrier.{csv,xlsx}
│   │   ├── Gerber_XIAO_Universal_23P_Carrier.zip
│   │   ├── Netlist_XIAO_Universal_23P_Carrier.enet
│   │   └── PickAndPlace_XIAO_Universal_23P_Carrier.{csv,xlsx}
│   └── project/
│       └── XIAO_Universal_23P_Carrier/          # Editable JLCEDA Pro (.eprj3) source
├── LICENSE
├── README.md
└── README_zh.md
```

---

## License

Released under the [MIT License](../LICENSE).
