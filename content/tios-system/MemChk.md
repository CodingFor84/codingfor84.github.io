# MemChk

Returns the amount of RAM currently available.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | HL = amount of RAM available, in bytes
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | BC, HL

If a system editor is open, this will always return 0 bytes available. System
edits use all of free RAM during the edit.
The amount returned may be inaccurate if there are any temporary variables
that are marked as dirty but not yet deleted. There are two ways/options to
solve this:

- The routine [`CleanAll`](CleanAll) can be used to remove all temporary
variables. This is fine as long as an application is not using
temporary variables. Temporary variables are returned by the
parser if the result is not RealObj or CplxObj, make sure that
none are still in use.
- Use the routine [`EnoughMem`](EnoughMem) instead, it will delete only temps
that are marked dirty.

### Example

Delete all temporary variables and then check if there is at least 100 bytes available.

```asm
B_CALL       CleanAll     ; delete all temporary
; variables
B_CALL       MemChk       ; HL = amount of mem free
;
LD           DE,100
OR           A            ; CA = 0
SBC          HL,DE        ; if CA = 1 then less than 100
; bytes are available
JR           C,Not_100    ; jump if < 100
```
