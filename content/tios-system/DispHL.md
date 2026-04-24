# DispHL

Converts the contents of HL to a decimal and writes it to the screen at current cursor position. The string displayed is always 5 characters and right justified. The large 5x7 font is used.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | HL = two-byte value to convert
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | String displayed. (OP1) = start of five character decimal number string, right <br> justified.
Registers destroyed: | AF, DE, HL

If the string does not fit on the current display row then it is truncated at the
screen's edge.

### Example

Set HL = 357 and display it starting in row 0 column 0.

```asm
LD           HL,0
LD           (curRow),HL      ; set cursor position
;
LD           HL,357
B_CALL       DispHL
RET
```

The output displayed is `" 357"` (with two leading spaces).
