# ClearRect

Clears a rectangular area on the screen (to Pixel off).

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | `H` = upper left corner pixel row <br> `L` = upper left corner pixel column <br> `D` = lower right corner pixel row <br> `E` = lower right corner pixel column
    --- Flags:       | `plotLoc`, (`IY` + `plotFlags`): <br> 0: update display and graph buffer <br> 1: update display only
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | ALL

Rectangle is defined by pixel coordinates, where row = 0, column = 0 is upper left corner of screen and row = 63, column = 95 is lower right corner of screen. Area includes row and column of both coordinates. 

Inputs must satisfy conditions: `D` >= `H`, `E` >= `L`

Modifies `saveSScreen` RAM area.

### Example

```asm
    LD HL,0000h
    LD DE,3F5Fh
    B_CALL FillRect         ; Make the whole screen
                            ; black
    LD H,0
    LD L,48
    LD D,31
    LD E,95
    B_CALL ClearRect        ; Clear the screen's top
                            ; right quarter
    B_CALL GetKey           ; Get key press
    B_JUMP JForceCmdNoChar  ; Exit app
```
