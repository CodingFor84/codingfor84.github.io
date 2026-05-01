# VPutSN

Displays a string of known length at the current pen location. Uses either the variable width font or the large 5x7 font.

The advantage to displaying the large font with this routine instead of the [PutS](PutS) routine, is the string can be placed at any location on the screen. With the [PutS](PutS) routine, the string can only be displayed in the 8 row by 16 column grid specified by (`curRow`) and (`curCol`).

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | `HL` = pointer to first character of string in RAM <br> `B` = number of characters to display
    --- Flags:       | `textInverse`, (`IY` + `textFlags`)    =  1 for reverse video <br> `textEraseBelow`, (`IY` + `textFlags`) = 1 to erase line below character <br> `textWrite`, (`IY` + `sGrFlags`)       = 1 to write to graph buffer not display <br> `fracDrawLFont`, (`IY` + `fontFlags`)  =  1 use 5x7 font <br> = 0 use variable width font (default)
    --- Others:      | (`penCol`) = pen column to display at <br> (`penRow`) = pen row to display at
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `CA` (carry) = 1 if could not fit on the row of the screen entirely
Registers destroyed: | `HL`

Pen location (0,0) is the upper left corner of the display. If `fracDrawLFont` is set, it must be reset. It is recommended that the following routine be placed in-line so that strings can be displayed from an application without copying them to RAM first. See the Display Routines section in Chapter 2 for further information.

```asm
VPutSN:
    PUSH AF
    PUSH DE
    PUSH IX
PP10:
    LD A,(HL)       ; get a character of string name
    INC HL
    B_CALL VPutMap  ; display one character of string
    JR C, PP11      ; JUMP IF NO ROOM ON LINE
    DJNZ PP10       ; display rest of string
PP11:
    POP IX
    POP DE
    POP AF
    RET
```

### Example

Display Hello world in variable width font at the current pen location.

```asm
    LD HL,Hellostr
    LD DE,OP1
    LD BC,14
    LDIR     ; copy string to RAM

    LD HL,OP1
    LD B,11  ; length of string
    B_CALL VPutSN

    RET

Hellostr:
    DB "Hello World"
```
