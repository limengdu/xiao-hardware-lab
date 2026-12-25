<div align="center">

# XIAO Hardware Lab（XIAO 开源硬件实验室）

**面向 Seeed Studio XIAO 生态的开源扩展板、转接板与 3D 打印外壳合集。**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Ecosystem](https://img.shields.io/badge/Ecosystem-Seeed%20Studio%20XIAO-2ea44f.svg)](#项目列表)
[![Open Source Hardware](https://img.shields.io/badge/Hardware-Open%20Source-f59e0b.svg)](#设计原则)

[English](README.md) | **简体中文**

</div>

---

## 项目列表

### 1. [`universal-23p-carrier/`](universal-23p-carrier/README_zh.md) — 全系通用 23 脚免焊扩展板与外壳

一块 `54 × 46 mm` 紧凑双层板，免焊兼容 **Seeed Studio XIAO 标准版（14P）**、**Sense 版（14P）** 与 **Plus 版（23P）**。板载 23 根镀金 U 形半孔弹簧针、标准 `2.54 mm` 排针引出、`4` 组并联 I2C 接口、大容量 `5V / 3V3 / GND` 电源母线、锂电池充放电与 `5 V` 升压、独立 `3.3 V` 传感器稳压，并配套适配 `2.01"` 圆角屏幕与 `1000 mAh` 电池的免支撑 PLA 打印外壳。

<table>
  <tr>
    <td width="50%" align="center">
      <a href="universal-23p-carrier/README_zh.md">
        <img src="universal-23p-carrier/assets/photos/hero-board-overview.jpg" alt="XIAO 全系通用 23 脚免焊扩展板实拍" width="100%" />
      </a><br/>
      <sub>已焊接成品（插装 XIAO nRF54LM20A Plus 23P）</sub>
    </td>
    <td width="50%" align="center">
      <a href="universal-23p-carrier/README_zh.md#3d-打印外壳可选">
        <img src="universal-23p-carrier/assets/renders/enclosure-pcb-side.png" alt="可选免支撑 3D 打印外壳效果图" width="100%" />
      </a><br/>
      <sub>可选免支撑 3D 打印外壳</sub>
    </td>
  </tr>
</table>

| 资源 | 快捷入口 |
| :--- | :--- |
| **项目说明** | [README_zh.md](universal-23p-carrier/README_zh.md) · [README.md](universal-23p-carrier/README.md) |
| **PCB 打样文件（Gerber）** | [Gerber_XIAO_Universal_23P_Carrier.zip](universal-23p-carrier/hardware/fabrication/Gerber_XIAO_Universal_23P_Carrier.zip) |
| **物料清单（BOM）** | [BOM_XIAO_Universal_23P_Carrier.xlsx](universal-23p-carrier/hardware/fabrication/BOM_XIAO_Universal_23P_Carrier.xlsx) · [CSV](universal-23p-carrier/hardware/fabrication/BOM_XIAO_Universal_23P_Carrier.csv) |
| **交互式手工焊接位号图** | [Soldering_Placement_Guide.html](universal-23p-carrier/hardware/docs/Soldering_Placement_Guide.html) |
| **外壳切片排版文件** | [xiao_enclosure_full_4part_plate.3mf](universal-23p-carrier/enclosure/out/xiao_enclosure_full_4part_plate.3mf) · [STEP](universal-23p-carrier/enclosure/out/xiao_enclosure_full_4part_plate.step) · [三件核心盘](universal-23p-carrier/enclosure/out/xiao_enclosure_plate.3mf) |

---

## 设计原则

- **易手工焊接**：阻容感与 LED 统一使用 `0603`（英制）及以上封装，芯片选用外露引脚封装，常规器件优先选用嘉立创基础库现货。
- **可拆装复用**：优先采用弹簧针卡槽、标准排针与模块化供电接口，方便不同 XIAO 核心板与传感器快速切换调试。
- **完整可复刻交付**：每个子项目独立收录可编辑工程源码（嘉立创EDA专业版 / KiCad）、打样 Gerber 与 BOM、焊接说明以及参数化 CAD 源码与可直接切片的 `3MF` / `STEP` 文件。

---

## 目录结构

仓库按项目分目录存放，后续新增的开发板与外壳将并排归档：

```text
xiao-hardware-lab/
├── universal-23p-carrier/     # 全系通用 23 脚免焊扩展板与免支撑外壳
│   ├── assets/                # 实物图、渲染图与示意图
│   ├── enclosure/             # 参数化 CAD 源码与可打印 3MF/STEP
│   ├── hardware/              # Gerber、BOM、坐标文件、PDF、焊接位号图与工程源码
│   ├── README.md
│   └── README_zh.md
├── LICENSE
├── README.md
└── README_zh.md
```

---

## 开源协议

本仓库中的所有硬件设计、结构模型与文档均基于 [MIT License](LICENSE) 开源。
