; 3DPlotter.app - Elegoo Neptune 4 / 4 Pro Cold-Start Template
; Bed: 225x225mm | Klipper | Verify rear auxiliary fan bar clearance
G90 ; absolute positioning
M104 S0 ; cold nozzle
M140 S0 ; cold bed
M106 S0 ; part & auxiliary fans off
G28 ; home all axes
G1 Z8.0 F1200 ; raise pen before XY travel
G1 X15 Y15 F5500 ; move to safe start park
M400 ; wait for moves to finish
