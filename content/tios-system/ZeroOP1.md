# ZeroOP1

Sets 11 bytes in OP(x) to 00h.

Note that this does not set the value to floating point 0.0.

See also: [ZeroOP](ZeroOP), [ZeroOP1](ZeroOP1), [ZeroOP2](ZeroOP2), [ZeroOP3](ZeroOP3)

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP(x) = all 11 bytes 00h
Registers destroyed: | `A`(= 0), `HL`
Combinations available: | (x) = 1, 2, 3

### Example

```asm
    ; Set OP2 contents to all 00h:
    ; OP2+0 OP2+1 OP2+3 OP2+4 OP2+5 OP2+6 OP2+7 OP2+8 OP2+9 OP2+10
    ; 00h         00h    00h   00h    00h  00h    00h    00h    00h    00h
    B_CALL ZeroOP2
```
