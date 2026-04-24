# InvertRect

Inverts a rectangular area on the screen (black pixels to white; white pixels to black).

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | H = upper left corner pixel row <br> L = upper left corner pixel column <br> D = lower right corner pixel row <br> E = lower right corner pixel column
    --- Flags:       | None
    --- Others:      | plotLoc, (IY + plotFlags): <br> 0: update display and graph buffer <br> 1: update display only
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | None

Rectangle is defined by pixel coordinates, where row = 0, column = 0 is the
upper left corner of screen and row = 63, column = 95 is the lower right corner
of screen.
Area includes row and column of both coordinates.
Inputs must satisfy conditions: D  H, E  L.
Modifies saveSScreen RAM area.

### Example

```asm
B_CALL        ClrLCDFull     ; Clear the screen
LD            HL,0           ; HL = upper left corner
LD            DE,3F5Fh       ; DE = lower right corner
B_CALL        InvertRect     ; Blacken entire screen
LD            HL,2030h       ; HL = middle of screen
LD            DE,3F5Fh       ; DE = lower right corner
B_CALL        InvertRect     ; Whiten lower right quadrant
B_CALL        GetKey         ; Get key press
```
