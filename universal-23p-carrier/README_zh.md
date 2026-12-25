<div align="center">

# Seeed Studio XIAO 全系通用 23 脚免焊扩展板

**一块 `54 × 46 mm` 紧凑双层板，免焊兼容 Seeed Studio XIAO 全系——标准版（14P）、Sense 版（14P）与 Plus 版（23P）。**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../LICENSE)
[![PCB Size](https://img.shields.io/badge/PCB-54%20%C3%97%2046%20mm%20%C2%B7%202--Layer-2f363d.svg)](#pcb-打样参数嘉立创)
[![XIAO Support](https://img.shields.io/badge/XIAO-Standard%20%7C%20Sense%20%7C%20Plus-2ea44f.svg)](#核心特性)
[![Hand Solder](https://img.shields.io/badge/Packages-%E2%89%A5%200603%20Hand--Solder-f59e0b.svg)](#手工焊接指南)
[![Enclosure](https://img.shields.io/badge/Enclosure-Support--Free%20PLA-6366f1.svg)](#3d-打印外壳可选)

[← 返回 XIAO Hardware Lab](../README_zh.md) · [English](README.md) | **简体中文**

<br/>

<img src="assets/photos/hero-board-overview.jpg" alt="已焊接成品：插装 XIAO nRF54LM20A Plus（23P）的通用 23 脚扩展板" width="90%" />

</div>

---

将未焊排针的裸板 **Seeed Studio XIAO** 从正上方直接按下卡入 23 根镀金弹性半孔探针，即可把包括 Plus 版密集 `1.27 mm` 邮票孔在内的全部引脚引出为标准 `2.54 mm` 排针，并自带 `4` 组并联 I2C 接口、大容量 `5V / 3V3 / GND` 电源母线、锂电池充放电升压电路以及独立的 `3.3 V` 传感器稳压供电。

## 实物与外壳展示

<table>
  <tr>
    <td width="50%" align="center">
      <img src="assets/photos/xiao-plus-23p-top.jpg" alt="插装 XIAO nRF54LM20A Plus 23P 实拍" width="100%" /><br/>
      <sub><b>XIAO nRF54LM20A Plus（23 脚）</b> — 两侧外圈与 Plus 邮票孔全部导通</sub>
    </td>
    <td width="50%" align="center">
      <img src="assets/photos/xiao-standard-14p-top.jpg" alt="插装 XIAO MG24 标准 14P 实拍" width="100%" /><br/>
      <sub><b>XIAO MG24（标准 14 脚）</b> — 外圈 14 脚导通，其余弹针平稳压在 FR-4 板边</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="assets/photos/spring-clips-macro.jpg" alt="0.35mm U 形半孔弹簧针与电源电路特写" width="100%" /><br/>
      <sub><b>23× 0.35 mm U 形半孔弹簧针</b> — 外侧圆孔焊牢，内侧腰形槽镂空，搭配 ≥ 0603 手焊电源电路</sub>
    </td>
    <td width="50%" align="center">
      <img src="assets/photos/demo-live-setup.jpg" alt="联调实拍：XIAO ESP32-C5、1000 mAh 锂电池、I2C 传感器、2.01 寸屏幕与 USB-C 充电" width="100%" /><br/>
      <sub><b>整机联调实拍（XIAO ESP32-C5）</b> — 1000 mAh 锂电池、I2C 传感器、2.01" 屏幕与 USB-C 充电</sub>
    </td>
  </tr>
</table>

### 可选免支撑 3D 打印外壳

在扩展板背面堆叠一块 `2.01"` 圆角屏幕模组（`40 × 50 × 10.8 mm`，配 `0.45 mm` 极窄齐平前框）与一块 `1000 mAh` 软包锂电池（`45 × 39 × 6 mm`），可选装带 `5 × 4` Grove 兼容 `M2.5` 孔阵的可拆卸顶盖（PCB 顶面净高 `20.5 mm`）。扩展板底座采用横向弹性悬臂卡扣与前后双侧敞口过线槽，接好线束无需拔线即可侧滑装入。

<table>
  <tr>
    <td width="33%" align="center">
      <img src="assets/renders/enclosure-pcb-side.png" alt="外壳 PCB 面效果图" width="100%" /><br/>
      <sub>PCB 正面视角（弹性卡扣与敞口过线槽）</sub>
    </td>
    <td width="33%" align="center">
      <img src="assets/renders/enclosure-screen-side.png" alt="外壳屏幕面效果图" width="100%" /><br/>
      <sub>屏幕背面视角（0.45 mm 齐平前框）</sub>
    </td>
    <td width="33%" align="center">
      <img src="assets/renders/enclosure-with-sensor-cap.png" alt="加装 20.5 mm 顶盖效果图" width="100%" /><br/>
      <sub>加装 20.5 mm 传感器顶盖</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" align="center">
      <img src="assets/renders/enclosure-cutaway.png" alt="裸机外壳内部堆叠剖视图" width="100%" /><br/>
      <sub>裸机内部堆叠剖视</sub>
    </td>
    <td width="33%" align="center">
      <img src="assets/renders/enclosure-cap-cutaway.png" alt="带顶盖整机剖视图" width="100%" /><br/>
      <sub>带顶盖整机剖视</sub>
    </td>
    <td width="33%" align="center">
      <img src="assets/renders/enclosure-full-plate.png" alt="四件免支撑打印排版图" width="100%" /><br/>
      <sub>四件免支撑打印排版</sub>
    </td>
  </tr>
</table>

---

## 核心特性

- **23 脚全系通用免焊弹夹槽** — 采用 `23×` `0.35 mm` 镀金 U 形半孔测试针（左 `13` 针、右 `10` 针），XIAO 裸板无需焊排针，垂直按下即可插拔：
  - **XIAO Plus（23P）**：两侧 23 个邮票孔全部弹性接触导通。
  - **XIAO 标准版 / Sense 版（14P）**：外圈 14 脚正常导通，其余 9 根多余弹针平稳顶在绝缘玻纤板边上。
- **充足的 `2.54 mm` 排针与多传感器扩展**
  - **左侧排针区**：双排 `D0–D6`（`2×7`）+ Plus 扩展排 `D11–D16`（`1×6`）。
  - **右侧排针区**：双排 `5V, GND, XIAO_3V3, D10–D7`（`2×7`）+ Plus 扩展排 `5V, GND, 3V3, D17–D19`（`1×6`）。
  - **4 组并联 I2C 排针（`H_I2C1–H_I2C4`）**：统一线序 `3V3 | GND | D5 (SCL) | D4 (SDA)`，板载 `4.7 kΩ` 上拉电阻（`R8, R9`）。
  - **电源母线区（`H_5V, H_3V3, H_GND`）**：`3×5` 排针，整板共提供 `8× 5V`、`12× 3.3V`、`12× GND` 接线位。
- **板载锂电池充放电、升压与独立 `3.3 V` 供电**
  - **防反接与开关**：卧式 `JST PH 2.0 2P` 电池座（`CN_BAT`），搭配 `AO3401A` P-MOS 防反接管（`Q1`）与侧拨开关（`SW1`）。
  - **充电与 `5 V` 升压（`U1` TP5400）**：约 `550 mA` 充电电流（`R1 + R2 = 2 kΩ`），经 `6.8 µH` 电感（`L1`）与 `SS34` 肖特基二极管（`D1`）稳定升压至 `5.0 V`。
  - **独立充电口 `USB1`（`TYPE-C 6P`）**：带 `5.1 kΩ` `CC1/CC2` 下拉电阻（`R6, R7`）与 `SS34` 防倒灌二极管（`D2`），支持单独给电池充电及带载外设。
  - **独立传感器稳压（`U2` AMS1117-3.3）**：最大 `800 mA`，专门给外部 `3V3` 母线和 I2C 传感器供电，与 XIAO 板载 `3.3 V`（`XIAO_3V3`）物理分离。
- **全板易手焊设计** — 阻容感与 LED 全部采用 `0603` 及以上封装；`USB1` 为宽间距 6P；所有芯片（`ESOP-8`、`SOT-223`、`SOT-23-3`）与二极管（`SMA`）均为外露引脚。

### 电源架构与两个 USB-C 接口分工

```mermaid
flowchart LR
    BAT["3.7V 锂电池<br/>(CN_BAT PH2.0)"] --> Q1["AO3401A<br/>防反接"]
    Q1 --> SW1["SW1<br/>总开关"]
    SW1 --> L1["6.8uH L1 +<br/>TP5400 升压"]
    USB1["扩展板 USB1<br/>(TYPE-C 6P)"] --> D2["SS34 D2<br/>防倒灌"]
    D2 --> V5["5V 总线<br/>(H_5V 与 XIAO 5V)"]
    USB1 --> U1CHG["TP5400 充电<br/>(~550mA)"]
    U1CHG --> BAT
    L1 --> D1["SS34 D1"]
    D1 --> V5
    V5 --> U2["AMS1117-3.3<br/>外设独立稳压"]
    U2 --> V33["外部 3V3<br/>(H_3V3 与 I2C ×4)"]
```

| 接口 | 作用 | 能否给扩展板电池充电 |
| :--- | :--- | :--- |
| **XIAO 顶部 USB-C** | 烧录固件、USB 数据通信、查看串口日志 | 仅充焊在 XIAO 背面电池焊盘上的电池 |
| **扩展板底部 `USB1`** | 给 `CN_BAT` 电池充电（红灯 `CHG` / 满电蓝灯 `FULL`）、给外接传感器提供大电流 `5V / 3.3V` | 可以，`SW1` 拨到 `OFF` 时也能安全充电 |

<div align="center">
  <br/>
  <img src="assets/photos/demo-powered-leds.jpg" alt="扩展板带电工作实拍：CHG 红灯与 PWR 蓝灯点亮" width="48%" /><br/>
  <sub>实拍状态指示：给 <code>CN_BAT</code> 电池充电并向外部排针供电时，<code>CHG</code>（红灯）与 <code>PWR</code>（蓝灯）点亮。</sub>
</div>

---

## 规格参数

| 项目 | 参数 |
| :--- | :--- |
| **板子尺寸** | `54.0 × 46.0 mm`（圆角 `R = 2.0 mm`，四角 `M2.5` 接地安装孔） |
| **板层与板厚** | `2 层` FR-4，`1.6 mm` 板厚，`1 oz` 铜厚 |
| **半孔弹针焊盘** | `23×` 外侧 `0.50 mm` 金属化圆孔 + 内侧 `0.50 × 1.50 mm` 金属化腰形长槽（`G85`） |
| **扩展排针** | `2.54 mm` 单排直插排针（`1×7P ×4`、`1×6P ×2`、`1×4P ×4`、`1×5P ×3`） |
| **电池输入** | 单节 `3.7 V` 锂电池，卧式 `JST PH 2.0 2P`（`CN_BAT`：左正 `+`、右负 `-`） |
| **充电输入** | `5 V` USB-C（`USB1`，纯供电 `TYPE-C 6P`） |
| **最小贴片封装** | `0603`（英制）电阻、电容、LED |
| **可选外壳** | 裸机 `64.0 × 60.0 × 28.0 mm`（配 `20.5 mm` 净高可拆卸顶盖整机 `46.2 mm`），双色免支撑 PLA，横向弹性悬臂卡扣，前后敞口过线槽（`0.4 mm` 喷嘴，`0.2 mm` 层高） |

---

## PCB 预览与原理图

<div align="center">
  <img src="assets/diagrams/pcb-top-preview.png" alt="PCB 顶层布局预览" width="85%" />
</div>

<details>
<summary><b>点击展开完整原理图</b></summary>
<br/>
<div align="center">
  <img src="assets/diagrams/schematic.png" alt="XIAO 通用 23P 扩展板原理图" width="100%" />
</div>
<p align="center">矢量 PDF：<a href="hardware/docs/Schematic_XIAO_Universal_23P_Carrier.pdf">Schematic_XIAO_Universal_23P_Carrier.pdf</a></p>
</details>

---

## 物料清单（BOM）

表格文件下载：[BOM_XIAO_Universal_23P_Carrier.xlsx](hardware/fabrication/BOM_XIAO_Universal_23P_Carrier.xlsx) · [BOM_XIAO_Universal_23P_Carrier.csv](hardware/fabrication/BOM_XIAO_Universal_23P_Carrier.csv)

| 序号 | 位号 | 参数 / 型号 | 封装 | 单板用量 | 立创编号 |
| :-: | :--- | :--- | :--- | :-: | :--- |
| 1 | `C1–C10` | `10 µF`（`CL10A106KP8NNNC`） | `0603` | 10 | `C19702` |
| 2 | `C11–C14` | `100 nF`（`CC0603KRX7R9BB104`） | `0603` | 4 | `C14663` |
| 3 | `CN_BAT` | `WAFER-PH2.0-2PWB`（卧贴） | `PH2.0-2P` | 1 | `C3029440` |
| 4 | `D1, D2` | `SS34` 肖特基二极管 | `SMA` | 2 | `C8678` |
| 5 | `H_3V3, H_5V, H_GND` | `PZ2.54-1x5PZZ-L11.5` | `2.54 mm 1×5P` | 3 | `C54876670` |
| 6 | `H_I2C1–H_I2C4` | `PZ2.54-1x4PZZ-L11.5` | `2.54 mm 1×4P` | 4 | `C54876669` |
| 7 | `H_L1, H_L2, H_R1, H_R2` | `PZ2.54-1x7PZZ-L11.5` | `2.54 mm 1×7P` | 4 | `C54876672` |
| 8 | `H_LP, H_RP` | `PZ2.54-1x6PZZ-L11.5` | `2.54 mm 1×6P` | 2 | `C54876671` |
| 9 | `L1` | `6.8 µH`（`FXL0420-6R8-M`） | `4.4 × 4.2 mm` | 1 | `C177241` |
| 10 | `LED1` | 红灯（`KT-0603R`，`CHG` 充电） | `0603` | 1 | `C2286` |
| 11 | `LED2, LED3` | 蓝灯（`KT-0603B`，`FULL / PWR`） | `0603` | 2 | `C2288` |
| 12 | `Q1` | `AO3401A` P-MOS 管 | `SOT-23-3` | 1 | `C15127` |
| 13 | `R1–R5` | `1 kΩ`（`0603WAF1001T5E`） | `0603` | 5 | `C21190` |
| 14 | `R6, R7` | `5.1 kΩ`（`0603WAF5101T5E`） | `0603` | 2 | `C23186` |
| 15 | `R8, R9` | `4.7 kΩ`（`0603WAF4701T5E`） | `0603` | 2 | `C23162` |
| 16 | `SW1` | `MSK12C02` 侧拨开关 | `SMD+TH` | 1 | `C431540` |
| 17 | `U1` | `TP5400` 充电 + 5 V 升压芯片 | `ESOP-8` | 1 | `C2891434` |
| 18 | `U2` | `AMS1117-3.3` 稳压芯片 | `SOT-223` | 1 | `C6186` |
| 19 | `USB1` | `TYPE-C 6P` 供电母座 | `SMD+TH` | 1 | `C456012` |

### 外采与可选配件

| 配件名称 | 规格 | 单套数量 | 说明 |
| :--- | :--- | :-: | :--- |
| **半孔镀金测试夹针** | 线径 `0.35 mm` U 形弹性钢针 | `23 根` | 单独外采（已排除出立创 BOM） |
| **软包锂电池**（可选） | `3.7 V`，`JST PH 2.0 2P` 插头 | `1` | 外壳电池仓适配 `45 × 39 × 6 mm`（如 `1000 mAh`） |
| **圆角屏幕模组**（可选） | `2.01"` 带壳成品（`40 × 50 × 10.8 mm`） | `1` | 适配可选外壳屏幕仓 |

---

## 打样、焊接与打印指南

### PCB 打样参数（嘉立创）

直接上传 [Gerber_XIAO_Universal_23P_Carrier.zip](hardware/fabrication/Gerber_XIAO_Universal_23P_Carrier.zip)，按以下配置下单即可：

- **尺寸与层数**：`54.0 × 46.0 mm`，`2 层` FR-4，`1.6 mm` 板厚，`1 oz` 铜厚
- **表面工艺**：哑黑色阻焊、白色字符；手焊样板选**有铅喷锡**（免费且好上锡），长期插拔量产建议选**沉金**
- **孔径与槽孔**：最小过孔内径 `0.30 mm`（免费档）。板内 `23` 个 `0.50 × 1.50 mm` 腰形金属化槽孔走标准 `G85` 钻铣，**半孔**与**方形槽孔金属化**均选**不需要**
- **贴片与钢网**：5 片手焊样板均选**不需要**；在立创商城传表配单时请留意每项起订量（如 `C19702` `10uF` 单板需 10 颗，按需加购备损）

### 手工焊接指南

用浏览器打开交互式位号图 [Soldering_Placement_Guide.html](hardware/docs/Soldering_Placement_Guide.html)，点击立创 `C` 编号料袋即可高亮对应焊位并勾选记录进度。

| 器件位号 | 方向与核对要点（正面朝上、`USB1` 在下方视角） |
| :--- | :--- |
| `C5–C10` 与 `C13, C14` | 中间横向一排 8 颗 `0603` 电容中，**左起第 4 颗（`C13`）与最右第 8 颗（`C14`）为 `100 nF`（`C14663`）**，其余 6 颗为 `10 µF`（`C19702`） |
| `LED1, LED2, LED3` | 正面绿点 / 背面绿色箭头尖（**负极 `-`**）全部**朝左（`←`）**；烙铁温度 `≤ 300 °C`，单焊盘 `< 3 s` |
| `D1, D2`（`SS34`） | 管体白色/银色粗竖杠（负极）全部**朝左（`←`）** |
| `U1`（`TP5400`） | 1 脚圆点朝**左下角（`↙`）**；底部中心散热焊盘（`GND`）焊牢 |
| `U2`（`AMS1117-3.3`） | 宽大金属散热片（4 脚 `3V3`）**朝上（`↑`）** |
| `CN_BAT`（`PH2.0-2P`） | 插口**朝下（`↓`）**，**左脚为正极 `BAT+`**，**右脚为负极 `GND-`**，插电池前务必核对线序 |
| `L1`（`6.8 µH`） | 无极性，两侧大焊盘上锡焊透 |

### 23 根 `0.35 mm` U 形半孔弹簧针安装方法

建议在焊高高的 `2.54 mm` 外圈排针**之前**装弹簧针：

1. **从板子背面往上穿**：保持 U 形弯底完整贴合背面，不要剪断。
2. **认准两只脚**：**短直脚**穿进外侧 `0.50 mm` 圆孔；**长弯脚**穿过内侧 `0.50 × 1.50 mm` 腰形长槽，让圆润折弯拐角朝向板子中心 XIAO 槽位，最上面斜出去的小尖朝外作为按入导向斜面。
3. **压平后只焊外侧圆孔**：用胶带从背面轻轻压平整排 U 形弯底，翻回**正面只给外侧圆孔点锡焊牢**；内侧腰形长槽严禁进锡，保证弹片自由伸缩。

### 3D 打印外壳（可选）

- 四件全盘（含可拆卸传感器顶盖）：[xiao_enclosure_full_4part_plate.3mf](enclosure/out/xiao_enclosure_full_4part_plate.3mf) 或 [xiao_enclosure_full_4part_plate.step](enclosure/out/xiao_enclosure_full_4part_plate.step)
- 三件核心盘（不含顶盖）：[xiao_enclosure_plate.3mf](enclosure/out/xiao_enclosure_plate.3mf) 或 [xiao_enclosure_plate.step](enclosure/out/xiao_enclosure_plate.step)
- 单独零件：[xiao_top_frame.3mf](enclosure/out/xiao_top_frame.3mf) / [STEP](enclosure/out/xiao_top_frame.step) 与 [xiao_sensor_cap.3mf](enclosure/out/xiao_sensor_cap.3mf) / [STEP](enclosure/out/xiao_sensor_cap.step)
- 推荐打印参数：**PLA**，`0.4 mm` 喷嘴，`0.2 mm` 层高，**全程免支撑**，`15–20%` 陀螺仪填充
- 参数化源码：[enclosure/src/enclosure.py](enclosure/src/enclosure.py)（顶部集中管理屏幕、电池、卡扣松紧、接缝间隙与顶盖净高）
- 校验与渲染脚本：`enclosure/src/check_interference.py`（干涉、六自由度限位与三维走线通道检测）、`enclosure/src/render_preview.py` 与 `enclosure/src/render_cap.py`（Blender 渲染）

---

## 目录结构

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
│       └── XIAO_Universal_23P_Carrier/          # 可编辑嘉立创EDA专业版（.eprj3）工程源码
├── LICENSE
├── README.md
└── README_zh.md
```

---

## 开源协议

本项目基于 [MIT License](../LICENSE) 开源。
