# PagedGet

Used for reading data from the archive with the Caching technique. This routine will return the next byte and also refill the cache when it is emptied. A call to the [`SetupPagedPtr`](SetupPagedPtr) routine must be done once before using this routine to retrieve data from the archive.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | These are initially set by the [`SetupPagedPtr`](SetupPagedPtr) routine and are updated each <br> time a call is made to the PagedGet routine. Applications do not need to <br> modify these RAM locations. <br> (pagedPN) = current Flash page. <br> (pagedGetPtr) = current Flash address.
Outputs:             ||
    --- Registers:   | ACC = byte read
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | ACC

Crossing ROM page boundaries is handled. See the [`SetupPagedPtr`](SetupPagedPtr),
[`LoadCIndPaged`](LoadCIndPaged), and [`LoadDEIndPaged`](LoadDEIndPaged) routines. Also, see the Accessing
Archived Variables Without Unarchiving section in Chapter 2.

### Example

```asm
LD           B,PageToGet
LD           DE,AddressToGet
B_CALL       SetupPagedPtr      ; setup paged get
;
B_CALL       PagedGet           ; ACC = byte from archive
LD           E,A                ; E = byte
;
B_CALL       PagedGet           ;
;
LD           D,A                ; DE = 2 bytes read from
; archive
```
