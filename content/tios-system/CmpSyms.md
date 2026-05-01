# CmpSyms

Compares Name @`HL` with Name @`DE`.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | `HL` = end of first name in RAM <br> `DE` = end of second name in RAM <br> `B` = length of name
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `C` = number of letters that match <br> `C` = original `B` if all letters match
    --- Flags:       | Carry set if Sym2 (`HL`) > Sym1 (`DE`)
    --- Others:      | None
Registers destroyed: | `AF`, `BC`, `DE`, `HL`

The names must be the same size. The name lengths should have already been compared before calling this routine.

### Example

```asm
                    ; See if the name last used for the Xlist variable in statistics is
                    ; the name "ZEBRA"
    LD HL,StZebra
    RST rMov9ToOP1  ; Move 9 bytes to OP1:
                    ; "ZEBRA" + junk
    LD DE,OP1+4
    LD HL,StatX+4
    LD B,5          ; compare 5 bytes
    B_CALL CmpSyms  ; If C = 5 then OP1 = StatX
                    ; name
    LD A,C
    CP 5
    JR Z,Match
    JR NoMatch

StZebra:    DB "ZEBRA"
```
