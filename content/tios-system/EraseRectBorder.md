# EraseRectBorder

Erases a rectangular outline on the screen (to white).

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | H = upper left corner pixel row <br> L = upper left corner pixel column <br> D = lower right corner pixel row <br> E = lower right corner pixel column
    --- Flags:       | plotLoc, (IY + plotFlags): <br> 0: update display and graph buffer <br> 1: update display only
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None <br> Flags      None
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
LD               HL,0000h
LD               DE,3F5Fh
B_CALL           DrawRectBorder   ; Draw an outline around the
; screen
B_CALL           GetKey           ; Get key press
B_CALL           EraseRectBorder  ; Erase an outline around
; the screen
B_CALL           GetKey           ; Get key press
B_JUMP           JForceCmdNoChar  ; Exit app
```
