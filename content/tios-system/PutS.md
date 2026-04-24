# PutS

Displays a zero (0) terminated string residing in RAM at the current cursor position. This routine uses the large 5x7 font.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | HL = pointer to start of string
    --- Flags:       | textInverse, (IY + textFlags) = 1 to display in reverse video <br> appAutoScroll, (IY + appFlags) = 1 to scroll if need to display past the <br> bottom of the display. <br> appTextSave, (IY + appFlags) = 1 to write character to textShadow also. <br> preClrForMode, (IY + newDispF) = 1 to preclear the character space before <br> writing. This is done when toggling <br> between inverted and noninverted.
    --- Others:      | (curRow) = cursor row position, (0 – 7) <br> (curCol) = cursor column position, (0 – 15)
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | Carry = 1 if entire string was displayed <br> Carry = 0 if string did not fit in the display
    --- Others:      | curRow and curCol are updated to the position after the last character <br> displayed.
Registers destroyed: | HL

To avoid having to copy strings from an application to RAM before using this
routine, it is much more efficient to place this routine inside of the
application. By doing so, the application can display strings without first
having to copy to RAM.

### Example

```asm
PutS:
PUSH         BC
PUSH         AF
LD           A,(winBtm)
LD           B,A         ; B = bottom line of window
PutS10:
LD           A,(HL)      ; get a character of string name
INC          HL
OR           A           ; end of string?
SCF                      ; indicate entire string was
; displayed
JR           Z, PutS20   ; yes --->
B_CALL       PutC        ; display one character of string
;
LD           A,(curRow)  ; check cursor position
CP           B           ; off end of window?
JR           C,PutS10    ; no, display rest of string
PutS20:
POP          BC          ; restore A (but not F)
LD           A,B
POP          BC          ; restore BC
RET
```
