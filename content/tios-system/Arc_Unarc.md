# Arc_Unarc

Swaps a variable between RAM and archive.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` contains variable name
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Symbol table and data area (RAM and Flash) modified.
Registers destroyed: | All

Destroys `OP3` as well. Will unarchive a variable already archived and will archive a variable that is currently unarchived. Gives an Err: Variable for any name that is not archivable or unarchivable (e.g., Groups cannot be unarchived and X cannot be archived). Gives an Err: Undefined for any name that does not already exist. Does memory checking to make sure there is enough space (in RAM or in Archive) to store the variable. Generates a memory error if not.

### Example

```asm
                       ; unarchive variable A (real
                       ; or complex) if it is
                       ; archived:
    B_CALL ZeroOP1     ; set OP1 to all 0s
    LD (OP1+1),tA      ; want to look for floating
                       ; point number named 'A'
    RST rFindSym       ; Data pointer -> DE
                       ; System pointer -> HL
                       ; C if none
    JR C, skip         ; does not exist, so skip
    CALL NzIfArchived  ; NZ if was in RAM already.
    JR Z, skip         ; not archived, so no need to
                       ; unarchive
    B_CALL Arc_Unarc   ; unarchive variable.
```

.....

```asm
NzlfArchived:
    LD A,B  ; B has page information, NZ
            ; if archived.
    OR A
    RET
```
