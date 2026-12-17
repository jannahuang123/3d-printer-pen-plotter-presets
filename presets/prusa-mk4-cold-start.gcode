; 3DPlotter.app - Prusa MK4 / MK4S Cold-Start Template
; Bed: 250x210mm | Skips G29 Loadcell nozzle tap & purge line
G90 ; absolute positioning
M104 S0 ; cold nozzle
M140 S0 ; cold bed
M106 S0 ; print fan off
G28 ; home all axes
G1 Z8.0 F1200 ; raise pen before XY travel
G1 X15 Y15 F5500 ; move to safe start park
M400 ; wait for moves to finish
