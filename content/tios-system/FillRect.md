# FillRect

Fills a rectangular area on the screen (to black).

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | H = upper left corner pixel row <br> L = upper left corner pixel column <br> D = lower right corner pixel row <br> E = lower right corner pixel column
    --- Flags:       | plotLoc, (IY + plotFlags): <br> 0: update display and graph buffer <br> 1: update display only
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

Rectangle is defined by pixel coordinates, where row = 0, column = 0 is the
upper left corner of screen and row = 63, column = 95 is the lower right corner
of screen.
Area includes row and column of both coordinates.
Inputs must satisfy conditions: D >= H, E >= L
Modifies saveSScreen RAM area.

### Example

```asm
;
B_CALL       ClrLCDFull         ; Clear the whole screen
LD           HL,1C2Ch
LD           DE,2232h
B_CALL       FillRect           ; Put black square in
; screen center
B_CALL       GetKey             ; Get key press
LD           H,0
LD           L,0
LD           D,63
LD           E,95
B_CALL       InvertRect         ; Turn to white square on
; black background
B_CALL       GetKey             ; Get key press
LD           H,0000h
LD           D,3F5Fh
B_CALL       InvertRect         ; Return to black square on
; white background
B_CALL       GetKey             ; Get key press
B_JUMP       JforceCmdNoChar    ; Exit app
```
