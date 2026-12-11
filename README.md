# 3D Printer Pen Plotter Presets & Safe Calibration Guide

Open-source bed dimensions, cold-nozzle start/end G-code headers, and hardware clearance notes for converting consumer 3D printers (Bambu Lab, Creality, Prusa, Elegoo, Anycubic, QIDI, Sovol, Flashforge) into pen plotters.

> **Prefer a zero-install browser workflow?**  
> If you don't want to run Python scripts or configure Inkscape plugins manually, you can generate **50 mm raised-pen dry-run calibration files**, **SVG-to-G-code**, **single-line Hershey fonts**, and **hatch fills** directly in your browser at **[3dplotter.app](https://3dplotter.app)**.

---

## Core Safety Rules Before Plotting

1. **Keep All Heaters Off (`M104 S0` / `M140 S0`)**: Never reuse a standard filament slicing profile. Keep nozzle and bed heaters disabled so the pen barrel is not exposed to heat and ink does not dry out.
2. **Verify Homing & Toolhead Clearance**: Watch your pen mount during `G28` homing—especially near front glass doors (X1C, P1S, K1C), Lidar/probe shrouds, and bed clips.
3. **Run a Raised-Pen Dry Run First**: Always run a pen-up travel test (`Z = +5 mm` above paper) before lowering ink onto cardstock or envelopes.

---

## Supported 3D Printer Presets (32 Models)

Each preset includes verified build volume, safe parking coordinates, and model-specific clearance notes:

### Bambu Lab
| Printer Model | Bed Size (X × Y) | Kinematics | Firmware | Interactive Setup & Preset |
| :--- | :--- | :--- | :--- | :--- |
| **Bambu Lab A1 mini** | 180 × 180 mm | Bedslinger | Bambu | [Setup Guide & Studio Preset](https://3dplotter.app/bambu-lab-a1-mini-pen-plotter) |
| **Bambu Lab A1** | 256 × 256 mm | Bedslinger | Bambu | [Setup Guide & Studio Preset](https://3dplotter.app/bambu-lab-a1-pen-plotter) |
| **Bambu Lab P1S** | 256 × 256 mm | CoreXY Enclosed | Bambu | [Setup Guide & Studio Preset](https://3dplotter.app/bambu-lab-p1s-pen-plotter) |
| **Bambu Lab X1 Carbon (X1C)** | 256 × 256 mm | CoreXY Enclosed | Bambu | [Setup Guide & Studio Preset](https://3dplotter.app/bambu-lab-x1c-pen-plotter) |
| **Bambu Lab P1P** | 256 × 256 mm | CoreXY Open | Bambu | [Setup Guide & Studio Preset](https://3dplotter.app/bambu-lab-p1p-pen-plotter) |
| **Bambu Lab P2S** | 256 × 256 mm | CoreXY Enclosed | Bambu | [Setup Guide & Studio Preset](https://3dplotter.app/bambu-lab-p2s-pen-plotter) |
| **Bambu Lab X2D** | 256 × 256 mm | CoreXY Enclosed | Bambu | [Setup Guide & Studio Preset](https://3dplotter.app/bambu-lab-x2d-pen-plotter) |
| **Bambu Lab H2D** | 350 × 320 mm | CoreXY Enclosed | Bambu | [Setup Guide & Studio Preset](https://3dplotter.app/bambu-lab-h2d-pen-plotter) |
| **Bambu Lab H2C** | 350 × 320 mm | CoreXY Enclosed | Bambu | [Setup Guide & Studio Preset](https://3dplotter.app/bambu-lab-h2c-pen-plotter) |
| **Bambu Lab A2L** | 333 × 320 mm | Bedslinger | Bambu | [Setup Guide & Studio Preset](https://3dplotter.app/bambu-lab-a2l-pen-plotter) |

### Creality
| Printer Model | Bed Size (X × Y) | Kinematics | Firmware | Interactive Setup & Preset |
| :--- | :--- | :--- | :--- | :--- |
| **Creality Ender-3 V3 SE** | 220 × 220 mm | Bedslinger | Marlin | [Setup Guide & Studio Preset](https://3dplotter.app/creality-ender-3-v3-se-pen-plotter) |
| **Creality Ender-3 V3** | 220 × 220 mm | Bedslinger | Klipper | [Setup Guide & Studio Preset](https://3dplotter.app/creality-ender-3-v3-pen-plotter) |
| **Creality Ender-3 V3 KE** | 220 × 220 mm | Bedslinger | Klipper | [Setup Guide & Studio Preset](https://3dplotter.app/creality-ender-3-v3-ke-pen-plotter) |
| **Creality Ender-3 V2** | 220 × 220 mm | Bedslinger | Marlin | [Setup Guide & Studio Preset](https://3dplotter.app/creality-ender-3-v2-pen-plotter) |
| **Creality Ender-3 S1 / S1 Pro** | 220 × 220 mm | Bedslinger | Marlin | [Setup Guide & Studio Preset](https://3dplotter.app/creality-ender-3-s1-pen-plotter) |
| **Creality K1C** | 220 × 220 mm | CoreXY Enclosed | Klipper | [Setup Guide & Studio Preset](https://3dplotter.app/creality-k1c-pen-plotter) |
| **Creality K1 Max** | 300 × 300 mm | CoreXY Enclosed | Klipper | [Setup Guide & Studio Preset](https://3dplotter.app/creality-k1-max-pen-plotter) |
| **Creality K2 Plus** | 350 × 350 mm | CoreXY Enclosed | Klipper | [Setup Guide & Studio Preset](https://3dplotter.app/creality-k2-plus-pen-plotter) |

### Prusa Research
| Printer Model | Bed Size (X × Y) | Kinematics | Firmware | Interactive Setup & Preset |
| :--- | :--- | :--- | :--- | :--- |
| **Original Prusa MK4** | 250 × 210 mm | Bedslinger | Prusa | [Setup Guide & Studio Preset](https://3dplotter.app/prusa-mk4-pen-plotter) |
| **Original Prusa MK4S** | 250 × 210 mm | Bedslinger | Prusa | [Setup Guide & Studio Preset](https://3dplotter.app/prusa-mk4s-pen-plotter) |
| **Original Prusa MK3S+** | 250 × 210 mm | Bedslinger | Prusa | [Setup Guide & Studio Preset](https://3dplotter.app/prusa-mk3s-plus-pen-plotter) |
| **Prusa CORE One+** | 250 × 220 mm | CoreXY Enclosed | Prusa | [Setup Guide & Studio Preset](https://3dplotter.app/prusa-core-one-pen-plotter) |
| **Original Prusa MINI+** | 180 × 180 mm | Bedslinger | Prusa | [Setup Guide & Studio Preset](https://3dplotter.app/prusa-mini-plus-pen-plotter) |

### Elegoo, Anycubic, QIDI, Sovol & Flashforge
| Printer Model | Bed Size (X × Y) | Kinematics | Firmware | Interactive Setup & Preset |
| :--- | :--- | :--- | :--- | :--- |
| **Elegoo Centauri Carbon** | 256 × 256 mm | CoreXY Enclosed | Klipper | [Setup Guide & Studio Preset](https://3dplotter.app/elegoo-centauri-carbon-pen-plotter) |
| **Elegoo Neptune 4 Pro** | 225 × 225 mm | Bedslinger | Klipper | [Setup Guide & Studio Preset](https://3dplotter.app/elegoo-neptune-4-pro-pen-plotter) |
| **Elegoo Neptune 4 Plus** | 320 × 320 mm | Bedslinger | Klipper | [Setup Guide & Studio Preset](https://3dplotter.app/elegoo-neptune-4-plus-pen-plotter) |
| **Elegoo Neptune 4 Max** | 420 × 420 mm | Bedslinger | Klipper | [Setup Guide & Studio Preset](https://3dplotter.app/elegoo-neptune-4-max-pen-plotter) |
| **Anycubic Kobra 3** | 250 × 250 mm | Bedslinger | Klipper | [Setup Guide & Studio Preset](https://3dplotter.app/anycubic-kobra-3-pen-plotter) |
| **Anycubic Kobra X** | 260 × 260 mm | Bedslinger | Klipper | [Setup Guide & Studio Preset](https://3dplotter.app/anycubic-kobra-x-pen-plotter) |
| **QIDI Plus4** | 305 × 305 mm | CoreXY Enclosed | Klipper | [Setup Guide & Studio Preset](https://3dplotter.app/qidi-plus4-pen-plotter) |
| **Sovol SV06 ACE** | 220 × 220 mm | Bedslinger | Klipper | [Setup Guide & Studio Preset](https://3dplotter.app/sovol-sv06-ace-pen-plotter) |
| **Flashforge Adventurer 5M** | 220 × 220 mm | CoreXY Open | Klipper | [Setup Guide & Studio Preset](https://3dplotter.app/flashforge-adventurer-5m-pen-plotter) |

---

## Quick CLI Calibration Script (`scripts/generate_calibration_square.py`)

Run the included standalone Python 3 script (no external dependencies) to generate a safe **50 × 50 mm raised-pen dry-run calibration square** centered on your build plate:

```bash
python3 scripts/generate_calibration_square.py --bed-x 180 --bed-y 180 --pen-up 8.0 --pen-down 5.0 -o a1_mini_dry_run.gcode
