# PutC

Displays a character and advance cursor.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | A = character to display
    --- Flags:       | textInverse, (IY+textFlags): 0 = normal character; 1 = invert character
    --- Others:      | curRow, curCol = display row and column values
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | curRow, curCol Updated
Registers destroyed: | None

This routine calls [`PutMap`](PutMap) to do the character display.
This may cause a screen scroll if on the bottom line.

### Example

```asm
LD        HL,0801h          ; curRow = 1, curCol = 8
LD        (curRow),HL
LD        A,"H"
B_CALL    PutC
LD        A,"I"
B_CALL    PutC
;(PutS might be more useful for multiple characters)
```
