# 3D Printer Pen Plotter Presets & Cold-Start G-Code Templates

Ready-to-use, cold-motion G-code startup headers, bed exclusion notes, and recommended Z-hop/feedrate presets for converting popular 3D printers into 2D pen plotters.

Generate full SVG-to-Gcode files (with dry-run previews, single-line text, and automatic bed-bound safety checks) directly in your browser at **[3DPlotter.app](https://3dplotter.app/)**.

---

## Inkscape Extension (One-Click SVG Export)

Use the free, offline-safe Inkscape extension in [`inkscape-extension/`](./inkscape-extension/) to export your selected paths (or full canvas) as a clean SVG and open **[3DPlotter.app](https://3dplotter.app/?utm_source=github&utm_medium=readme&utm_campaign=inkscape_extension)** with your printer preset ready.

- Compatible with Inkscape 1.2, 1.3, and 1.4
- Zero background network requests (MIT licensed)
- Quick setup: copy `send_to_3dplotter.inx` and `send_to_3dplotter.py` into your Inkscape `User extensions` folder — see [`inkscape-extension/README.md`](./inkscape-extension/README.md) for details.

---

## Supported Printers & Presets

### Bambu Lab
* **[Bambu Lab A1 / A1 mini Pen Plotter Guide](https://3dplotter.app/bambu-lab-a1-mini-pen-plotter)** (`180×180 mm` / `256×256 mm` open gantry)
* **[Bambu Lab P1S Pen Plotter G-Code Generator](https://3dplotter.app/bambu-lab-p1s-pen-plotter)** (`256×256 mm` CoreXY, enclosed — front-left `18×28 mm` exclusion zone note)
* **[Bambu Lab X1C Pen Plotter G-Code Generator](https://3dplotter.app/bambu-lab-x1c-pen-plotter)** (`256×256 mm` CoreXY, enclosed — lid clearance & cold-start notes)

### Creality
* **[Creality Ender-3 V3 SE / KE Pen Plotter Guide](https://3dplotter.app/creality-ender-3-v3-se-pen-plotter)** (`220×220 mm` Marlin, skips `G29` CR-Touch crash)
* **[Creality K1 / K1C Pen Plotter Guide](https://3dplotter.app/creality-k1-pen-plotter)** (`220×220 mm` Klipper CoreXY, `M106 S0` fan off)

### Elegoo
* **[Elegoo Neptune 4 / 4 Pro Pen Plotter Guide](https://3dplotter.app/elegoo-neptune-4-pen-plotter)** (`225×225 mm` Klipper, rear fan bar clearance note)

### Prusa
* **[Prusa MK4 / MK4S Pen Plotter Guide](https://3dplotter.app/prusa-mk4-pen-plotter)** (`250×210 mm` Nextruder, skips `G29` Loadcell nozzle tap)

---

## Cold-Start G-Code Templates (`presets/`)

All templates in `/presets` disable nozzle/bed heaters (`M104 S0`, `M140 S0`), disable part-cooling fans (`M106 S0`), strip filament purge lines, and raise Z before XY travel moves.

| Printer | Bed Size | Safe Plot Area | Default Z-Hop | Draw / Travel | Template File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Bambu Lab P1S / X1C | `256 × 256 mm` | `~220 × 228 mm` | `3.0 mm` | `2400 / 6000` | `presets/bambu-lab-p1s-x1c-cold-start.gcode` |
| Creality Ender-3 V3 SE / KE | `220 × 220 mm` | `~185 × 205 mm` | `3.0 mm` | `2000 / 5000` | `presets/creality-ender-3-v3-se-cold-start.gcode` |
| Creality K1 / K1C | `220 × 220 mm` | `~185 × 205 mm` | `3.0 mm` | `2400 / 6000` | `presets/creality-k1-cold-start.gcode` |
| Elegoo Neptune 4 / 4 Pro | `225 × 225 mm` | `~190 × 210 mm` | `3.0 mm` | `2200 / 5500` | `presets/elegoo-neptune-4-cold-start.gcode` |
| Prusa MK4 / MK4S | `250 × 210 mm` | `~215 × 195 mm` | `3.0 mm` | `2200 / 5500` | `presets/prusa-mk4-cold-start.gcode` |

---

## Safety Disclaimer
Always perform a **cap-on dry run** with your hand near the power switch before plotting with ink. Verify your pen holder's X/Y offset from the nozzle tip using the free 50mm calibration preview at [3DPlotter.app/studio](https://3dplotter.app/studio).
