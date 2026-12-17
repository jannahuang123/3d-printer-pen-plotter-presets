; 3DPlotter.app - Bambu Lab P1S / X1C Cold-Start Template
; Bed: 256x256mm | Safe Zone: ~220x228mm | Remove top glass lid for tall markers
G90 ; absolute positioning
M104 S0 ; cold nozzle
M140 S0 ; cold bed
M106 S0 ; part cooling fan off
G28 ; home all axes
G1 Z8.0 F1200 ; raise pen before XY travel
G1 X30 Y35 F6000 ; park clear of front-left 18x28mm exclusion zone
M400 ; wait for moves to finish
