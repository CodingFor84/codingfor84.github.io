# LoadDEIndPaged

Read two consecutive bytes of data from any ROM page. The main use of this routine is for applications to read data from variables that are archived, without having to unarchive them to RAM first.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | B = ROM page of first of two bytes to read <br> HL = address of byte on the ROM page, <br> (4000h–7FFFh)
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | E = first byte read <br> D = second byte read
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | DE, C

B, HL are set to the address of the second byte read. If the second byte of
data is not on the same ROM page as the first, the switch to the next ROM
page is handled. See the [`LoadCIndPaged`](LoadCIndPaged) routine. Also, see the Accessing
Archived Variables Without Unarchiving section in Chapter 2.

### Example

Read two bytes of data from ROM page 0Ch, address 4006h.

```asm
LD                  B,0ch               ; ROM page
LD                  HL,4006h            ; offset
;
B_CALL              LoadDEIndPaged      ; D = byte @ (4007h),
; E = byte @(4006h)
RET
```
