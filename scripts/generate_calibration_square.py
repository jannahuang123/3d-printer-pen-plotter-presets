
```python
#!/usr/bin/env python3
"""
Generate a safe, cold-nozzle 50x50 mm pen-plotter calibration square G-code file.
Default Z heights keep the pen raised for a safe dry-run clearance check.
Full visual SVG/text-to-G-code editor: https://3dplotter.app
"""

import argparse


def build_calibration_gcode(
    bed_x: float,
    bed_y: float,
    offset_x: float,
    offset_y: float,
    pen_up_z: float,
    pen_down_z: float,
    feed_draw: int,
    feed_travel: int,
    square_size: float = 50.0,
) -> str:
    cx = (bed_x / 2.0) + offset_x
    cy = (bed_y / 2.0) + offset_y
    half = square_size / 2.0

    x0, y0 = round(cx - half, 3), round(cy - half, 3)
    x1, y1 = round(cx + half, 3), round(cy + half, 3)
    park_x, park_y = 10.0, round(max(10.0, bed_y - 10.0), 3)

    lines = [
        "; Generated with 3d-printer-pen-plotter-presets (https://3dplotter.app)",
        f"; Bed: {bed_x}x{bed_y} mm | Offset: ({offset_x}, {offset_y}) mm",
        f"; Pen Up Z: {pen_up_z} mm | Pen Down Z: {pen_down_z} mm",
        "G21 ; Set units to millimeters",
        "G90 ; Absolute positioning",
        "M104 S0 ; Ensure hotend heater stays OFF",
        "M140 S0 ; Ensure bed heater stays OFF",
        "G28 ; Home all axes",
        f"G0 Z{pen_up_z + 5.0:.2f} F{feed_travel} ; Safe clearance lift",
        f"G0 X{x0} Y{y0} F{feed_travel} ; Move to start corner",
        f"G1 Z{pen_down_z:.2f} F600 ; Lower pen to draw height",
        f"G1 X{x1} Y{y0} F{feed_draw}",
        f"G1 X{x1} Y{y1} F{feed_draw}",
        f"G1 X{x0} Y{y1} F{feed_draw}",
        f"G1 X{x0} Y{y0} F{feed_draw}",
        f"G0 Z{pen_up_z + 5.0:.2f} F{feed_travel} ; Lift pen",
        "M400 ; Wait for moves to finish",
        f"G0 X{park_x} Y{park_y} F{feed_travel} ; Park toolhead",
        "M84 ; Disable steppers",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate 50mm pen plotter calibration G-code.")
    parser.add_argument("--bed-x", type=float, default=256.0, help="Bed width in mm (default: 256)")
    parser.add_argument("--bed-y", type=float, default=256.0, help="Bed depth in mm (default: 256)")
    parser.add_argument("--offset-x", type=float, default=0.0, help="Pen X offset from nozzle in mm")
    parser.add_argument("--offset-y", type=float, default=0.0, help="Pen Y offset from nozzle in mm")
    parser.add_argument("--pen-up", type=float, default=8.0, help="Pen-up travel Z height in mm (default: 8.0)")
    parser.add_argument("--pen-down", type=float, default=5.0, help="Pen-down Z height in mm (default: 5.0 for safe dry run)")
    parser.add_argument("--feed-draw", type=int, default=1500, help="Drawing feedrate mm/min")
    parser.add_argument("--feed-travel", type=int, default=3600, help="Travel feedrate mm/min")
    parser.add_argument("-o", "--output", default="calibration_50mm.gcode", help="Output .gcode filename")
    args = parser.parse_args()

    gcode = build_calibration_gcode(
        bed_x=args.bed_x,
        bed_y=args.bed_y,
        offset_x=args.offset_x,
        offset_y=args.offset_y,
        pen_up_z=args.pen_up,
        pen_down_z=args.pen_down,
        feed_draw=args.feed_draw,
        feed_travel=args.feed_travel,
    )
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(gcode)
    print(f"Saved {args.output} ({args.bed_x}x{args.bed_y} mm bed)")


if __name__ == "__main__":
    main()
