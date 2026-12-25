<div align="center">

# XIAO Hardware Lab

**Open-source carrier boards, breakout PCBs, and 3D-printed enclosures for the Seeed Studio XIAO ecosystem.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Ecosystem](https://img.shields.io/badge/Ecosystem-Seeed%20Studio%20XIAO-2ea44f.svg)](#projects)
[![Open Source Hardware](https://img.shields.io/badge/Hardware-Open%20Source-f59e0b.svg)](#design-principles)

**English** | [简体中文](README_zh.md)

</div>

---

## Projects

### 1. [`universal-23p-carrier/`](universal-23p-carrier/README.md) — Universal 23-Pin Solderless Carrier & Enclosure

A compact `54 × 46 mm` 2-layer carrier board compatible with **Seeed Studio XIAO Standard (14P)**, **Sense (14P)**, and **Plus (23P)** with zero soldering on the XIAO module. Features 23 gold-plated U-bend spring clips, standard `2.54 mm` breakouts, `4×` parallel I2C ports, a generous `5V / 3V3 / GND` power bus, onboard LiPo charging + `5 V` boost + dedicated `3.3 V` sensor LDO, and an optional support-free PLA enclosure for a `2.01"` display and `1000 mAh` battery.

<table>
  <tr>
    <td width="50%" align="center">
      <a href="universal-23p-carrier/README.md">
        <img src="universal-23p-carrier/assets/photos/hero-board-overview.jpg" alt="XIAO Universal 23-Pin Carrier overview" width="100%" />
      </a><br/>
      <sub>Assembled Carrier Board (XIAO nRF54LM20A Plus 23P)</sub>
    </td>
    <td width="50%" align="center">
      <a href="universal-23p-carrier/README.md#3d-printed-enclosure-optional">
        <img src="universal-23p-carrier/assets/renders/enclosure-pcb-side.png" alt="Optional support-free 3D-printed enclosure" width="100%" />
      </a><br/>
      <sub>Optional Support-Free 3D-Printed Enclosure</sub>
    </td>
  </tr>
</table>

| Resource | Link |
| :--- | :--- |
| **Project Guide** | [README.md](universal-23p-carrier/README.md) · [README_zh.md](universal-23p-carrier/README_zh.md) |
| **PCB Fabrication (Gerber)** | [Gerber_XIAO_Universal_23P_Carrier.zip](universal-23p-carrier/hardware/fabrication/Gerber_XIAO_Universal_23P_Carrier.zip) |
| **Bill of Materials (BOM)** | [BOM_XIAO_Universal_23P_Carrier.xlsx](universal-23p-carrier/hardware/fabrication/BOM_XIAO_Universal_23P_Carrier.xlsx) · [CSV](universal-23p-carrier/hardware/fabrication/BOM_XIAO_Universal_23P_Carrier.csv) |
| **Interactive Soldering Map** | [Soldering_Placement_Guide.html](universal-23p-carrier/hardware/docs/Soldering_Placement_Guide.html) |
| **Enclosure Print Plate** | [xiao_enclosure_full_4part_plate.3mf](universal-23p-carrier/enclosure/out/xiao_enclosure_full_4part_plate.3mf) · [STEP](universal-23p-carrier/enclosure/out/xiao_enclosure_full_4part_plate.step) · [3-Part Core](universal-23p-carrier/enclosure/out/xiao_enclosure_plate.3mf) |

---

## Design Principles

- **Hand-Solder Friendly** — Passive components and LEDs use `0603` (imperial) or larger packages, ICs use exposed-lead footprints, and common parts prioritize JLCPCB Basic Library availability.
- **Reusable & Solderless Prototyping** — Favor spring-clip sockets, pluggable headers, and modular power paths so XIAO boards and sensors can be swapped cleanly across projects.
- **Complete Reproducible Deliverables** — Each project folder ships editable EDA source files (JLCEDA Pro / KiCad), production-ready Gerbers & BOMs, assembly docs, and parametric CAD Python sources alongside ready-to-slice `3MF` / `STEP` files.

---

## Repository Structure

Each board, accessory, or enclosure lives in its own top-level folder so new designs can be added side by side:

```text
xiao-hardware-lab/
├── universal-23p-carrier/     # 23-pin solderless XIAO carrier + support-free enclosure
│   ├── assets/                # Photos, renders, and diagrams
│   ├── enclosure/             # Parametric CAD source + ready-to-print 3MF/STEP
│   ├── hardware/              # Gerbers, BOM, PnP, PDFs, soldering map, JLCEDA source
│   ├── README.md
│   └── README_zh.md
├── LICENSE
├── README.md
└── README_zh.md
```

---

## License

All hardware designs, CAD models, and documentation in this repository are released under the [MIT License](LICENSE).
