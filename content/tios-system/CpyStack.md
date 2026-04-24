# CpyStack

Copies nine-bytes from one of the systems nine-byte stacks, FPS and ES. Only the FPS (Floating Point Stack) is documented for application use. This routine should be used in the manner described in the example.

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | C = number of bytes from the next free byte in the stack back to the entry <br> copying from. This will always be a multiple of nine. <br> HL = address of next free byte for the stack, for the FPS the address is stored <br> in the bytes (FPS). <br> DE = pointer to the nine-bytes of RAM to copy the entry to.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | HL = pointer to byte after the entry just copied from. <br> DE = DE + 9
    --- Flags:       | None
    --- Others:      | Nine bytes copied to the RAM from the stack entry.
Registers destroyed: | All

See Floating Point Stack documentation.

### Example

Copy from FPS10 to OP2.

```asm
LD                 HL,(FPS)   ; copy to FPS
LD                 DE,(OP2)   ; start of 9 bytes to copy to
; FPS10
;
LD                 C,(10+1)*9 ; C = offset back to FPS10,
; 11*9 bytes

;
B_CALL             CpyStack   ; copy to OP2 from FPS10
;
```
