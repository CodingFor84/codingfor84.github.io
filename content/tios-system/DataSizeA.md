# DataSizeA

Computes the size, in bytes, of the data portion of a variable that has two size bytes as part of its data storage. This routine applies to equations, lists, matrices, programs, AppVars.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | ACC = data type <br> BC = two byte size information: dimension, number of bytes, number of <br> elements
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | DE = size of data storage in bytes
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

If the variable's data area has size information, like a list has two bytes for
number of elements, then those bytes are included in the computation.

### Example

```asm
; Find the size in bytes of a complex list with 5 elements:
LD          A,CListObj      ; ACC = data type information,
; cplx list
LD          BC,5            ; number elements
;
B_CALL      DataSizeA       ; DE = size of data storage
;
;
;          5 elements *18 for each = 90
;          2 size bytes               =   2
;                                     ----
;                                       92
```
