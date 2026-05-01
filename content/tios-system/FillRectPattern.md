# FillRectPattern

Fills a rectangular area on the screen with a pattern.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | `H` = upper left corner pixel row <br> `L` = upper left corner pixel column <br> `D` = lower right corner pixel row <br> `E` = lower right corner pixel column
    --- Flags:       | `plotLoc`, (`IY` + `plotFlags`): <br> 0: update display and graph buffer <br> 1: update display only
    --- Others:      | `RectFillPHeight` = pattern's height in pixel rows (byte, 1 - 8) <br> `RectFillPWidth` = pattern's width in pixel columns (byte, 1 - 8) <br> `RectFillPattern` = one-byte for each pattern pixel row <br> Pattern is right justified -- bit 0 is right-most pixel in pattern row. First byte is the top row of the pattern.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | ALL

Rectangle is defined by pixel coordinates, where row = 0, column = 0 is upper left corner of screen and row = 63, column = 95 is lower right corner of screen. Area includes row and column of both coordinates. 

Inputs must satisfy conditions: `D` >= `H`, `E` >= `L`

You should not use the right-most column (95). This routine fails if you try to use it. 

Modifies `saveSScreen` RAM area. 

The pattern is written across the screen and is truncated at the right edge of the specified rectangle. The pattern will also be truncated at the bottom of the rectangle if needed.

### Example

```asm
    B_CALL ClrLCDFull  ; Clear the whole screen
    LD A,6             ; Pattern is 6 pixels
                       ; high
    LD (RectFillPHeight),A
    LD A,4                  ; Pattern is 4 pixels
                            ; wide
    LD (RectFillPWidth),A
    LD HL,MyPattern         ; Copy source is the
                            ; pattern in this code
    LD DE,RectFillPattern   ; Copy destination is the
                            ; pattern buffer
    LD BC,6                 ; Copy 6 bytes
    LDIR                    ; Copy pattern to pattern
                            ; buffer
    LD HL,1F2Fh
    LD DE,3F5Eh             ; Coordinates of the full
                            ; screen except last
                            ; column
    B_CALL FillRectPattern  ; Fill it with the
                            ; pattern
    B_CALL GetKey           ; Get key press
    B_JUMP JForceCmdNoChar  ; Exit app
MyPattern:    DB 0Fh, 07h, 03h, 01h, 03h, 07h
```
