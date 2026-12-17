; 3DPlotter.app - Creality K1 / K1C Cold-Start Template
; Bed: 220x220mm | Klipper CoreXY | Remove top lid for tall markers
G90 ; absolute positioning
M104 S0 ; cold nozzle
M140 S0 ; cold bed
M106 S0 ; disable toolhead & auxiliary fans
G28 ; home all axes
G1 Z8.0 F1200 ; raise pen before XY travel
G1 X15 Y15 F6000 ; move to safe start park
M400 ; wait for moves to finish
