; 3DPlotter.app - Creality Ender-3 V3 SE / KE Cold-Start Template
; Bed: 220x220mm | Skips G29 CR-Touch bed probing & purge line
G90 ; absolute positioning
M104 S0 ; cold nozzle
M140 S0 ; cold bed
M106 S0 ; part cooling fan off
G28 ; home all axes
G1 Z8.0 F1200 ; raise pen before XY travel
G1 X15 Y15 F5000 ; move to safe start park
M400 ; wait for moves to finish
