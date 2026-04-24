# LoadCIndPaged

Reads a byte of data from any ROM page. Main use is for applications to read data from variables that are archived, without having to unarchive them to RAM first.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | B = ROM page to read byte from <br> HL = address of byte on the ROM page, <br> (4000h–7FFFh)
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | C = byte of data from input ROM page and Offset
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | C

B, HL are not changed. See the [`LoadDEIndPaged`](LoadDEIndPaged) routine. Also, see the
Accessing Archived Variables Without Unarchiving section in Chapter 2.

### Example

Read the byte of data from ROM page 0Ch, address 4006h.

```asm
LD           B,0ch            ; ROM page
LD           HL,4006h         ; offset
;
B_CALL       LoadCIndPaged    ; C = byte
RET
```
