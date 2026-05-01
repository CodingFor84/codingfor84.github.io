# VPutMap

Displays a character at the current pen location. Uses either the variable width font or the large 5x7 font.

The advantage to displaying the large font with this routine instead of the [PutC](PutC) routine is the character can be placed at any location on the screen.

With [PutC](PutC) routine, the characters can only be displayed in the 8 row by 16 column grid specified by (`curRow`) and (`curCol`).

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | `ACC` = character to display
    --- Flags:       | `textInverse`, (`IY` + `textFlags`) = 1 for reverse video <br> `textEraseBelow`, (`IY` + `textFlags`) = 1 to erase line below character applies to <br> variable width font only <br> `textWrite`, (`IY` + `sGrFlags`) = 1 to write to graph buffer instead of the display <br> `fracDrawLFont`, (`IY` + `fontFlags`) = 1 to use large font, not small font
    --- Others:      | (`penCol`) = pen column to display at <br> (`penRow`) = pen row to display at
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `CA` (carry) = 1 if could not fit in screen
Registers destroyed: | ALL but `BC` and `HL`

Pen location (0,0) is the upper left corner of the display. The formatting flags are normally reset. An application should make sure that these flags are managed properly during execution and reset before returning to normal system operation.

### Example

Draw the character `C` at pen location (0,0):

```asm
    LD HL,0
    LD (penCol),HL  ; set penRow and penCol
    LD A,'C'
    B_CALL VPutMap
```
