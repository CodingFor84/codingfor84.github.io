# CloseEditBufNoR

Closes edit buffer, but does not delete it.

--|--
Category:            | Edit
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | editOpen, (IY + editFlags) set if open
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Adjusts free RAM pointers
Registers destroyed: | All

An edit session allocates all available RAM, but generally only a portion of that
RAM is actually used.
This routine is used to free up any extra RAM after an edit is finished and
before the parser is invoked to evaluate the input.
Same as:
B_CALL         [`CanAlphIns`](CanAlphIns)          ; cancel alpha and insert
; mode
B_CALL         [`CloseEditEqu`](CloseEditEqu)        ; return edit buffer to
; user memory
RET

### Example

```asm
;
B_CALL         IsEditEmpty         ; is edit buffer empty?
JR             NZ, NotEmpty        ; no
B_CALL         CloseEditBuf        ; close & delete buffer
; without parsing
RET
NotEmpty:
B_CALL         CloseEditBufNoR     ; close but do not delete
CALL           AtName              ; Name of edit buffer
B_CALL         ParseInp            ; parse. result -> OP1
; store result
B_CALL         ReleaseBuffer       ; throw away edit buffer.
RET
AtName:
LD             HL, `@'
LD             A, EquObj
LD             (OP1), A
LD             (OP1+1), HL
XOR            A
LD             (OP1+3), A
RET
```
