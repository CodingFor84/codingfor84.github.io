# PutPS

Displays a string with a leading length byte residing in RAM, at the current cursor position, and stops at the bottom of the display. This routine uses the large 5x7 font.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | HL = pointer to length byte of string followed by the string
    --- Flags:       | textInverse, (IY + textFlags) = 1 to display in reverse video <br> appAutoScroll, (IY + appFlags) = 1 to scroll if need to display past the <br> bottom of the display. <br> appTextSave, (IY + appFlags) = 1 to write character to textShadow also. <br> preClrForMode, (IY + newDispF) = 1 to preclear the character space before <br> writing. This is done when toggling <br> between inverted and noninverted.
    --- Others:      | (curRow) = cursor row position, (0 – 7) <br> (curCol) = cursor column position, (0 – 15)
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | Carry = 1 if entire string was displayed <br> Carry = 0 if string did not fit in the display
    --- Others:      | curRow and curCol are updated to the position after the last character <br> displayed.
Registers destroyed: | All but DE

It is recommended that this routine be placed in-line so that strings can be
displayed from an application without copying them to RAM first. See the
Display Routines section in Chapter 2 for further information.

### Example

```asm
PutPS:
LD           A,(HL)      ; A = length of string
INC          HL
OR           A
RET          Z           ; IF LENGTH IS 0 RET
PutPS10:
LD           A,(HL)      ; get a character of string name
INC          HL
PutPS20:
B_CALL       PutC        ; display one character of string
PutPS30:
LD           A,(curRow)
LD           C,A
LD           A,(winBtm)
CP           C           ; IS CURSOR OFF SCREEN ?
RET          Z           ; RET IF YES
;
DJNZ         PutPS10     ; display rest of string
RET
```
