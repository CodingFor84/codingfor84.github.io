# PutMap

Displays a character in the large font without affecting cursor position.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | ACC = character to display, see TI83plus.inc
    --- Flags:       | textInverse, (IY + textFlags) = 1 to display in reverse video <br> appTextSave, (IY + appFlags) = 1 to write char to textShadow also <br> preClrForMode, (IY + newDispF) = 1 to preclear the character space before <br> writing <br> This is done when toggling between inverted and uninverted.
    --- Others:      | (curRow) = home screen row to display in, 0-7 <br> (curCol) = home screen column to display in, 0-15
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | None

See: [`PutC`](PutC).

### Example

Display char C in row 3 column 4:

```asm
LD           HL,4*256+3
LD           (curRow),HL       ; set curRow & curCol
;
LD           A,'C'
B_CALL       PutMap
;
```
