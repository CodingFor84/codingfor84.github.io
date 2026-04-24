# Load_SFont

Copies small font attributes to RAM for a particular display character.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | HL = offset into small font table
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | HL = pointer to sFont_record RAM
    --- Flags:       | None
    --- Others:      | sFont_record...sFont_record + 7 = font
Registers destroyed: | DE, HL

This might be useful, if you wish to write your own [`LoadPattern`](LoadPattern) or [`VPutMap`](VPutMap)
routine for displaying small display characters. The system character fonts
(large and small) use eight-bytes per character.
To convert a character number to a table offset, multiply the number by
eight.

### Example

Find the width of the small display character f:

```asm
LD           A,'F'
LD           L,A
LD           H,0
ADD          HL,HL           ; * 2 turn character into an
; offset.
ADD          HL,HL           ; * 4
ADD          HL,HL           ; * 8 multiply by 8 to get
; table offset.
B_CALL       Load_SFont      ; sFont_record =
; 03,00,02,04,06,04,04,00
LD           A,(HL)          ; 1st byte is width
```
