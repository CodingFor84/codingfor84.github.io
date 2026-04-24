# SetupPagedPtr

Initializes the process of reading data from the archive using the caching method. The [`PagedGet`](PagedGet) routine is used to read data from the archive after this initialization routine is called.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | Start address of the first byte of data to be read <br> B = ROM page of the first byte <br> DE = address of first byte, on the ROM page <br> (4000h–7FFFh)
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | These outputs are inputs to the [`PagedGet`](PagedGet) routine. An application should not <br> change these values directly. <br> pagedCount = 0 on first call <br> pagedPN = current Flash page <br> pagedGetPtr = current Flash address
Registers destroyed: | None

See the [`PagedGet`](PagedGet) routine. Also, see the Accessing Archived Variables
Without Unarchiving section in Chapter 2.

### Example

```asm
LD         B,PageToGet
LD         DE,AddressToGet
B_CALL     SetupPagedPtr     ; setup paged get
;
B_CALL     PagedGet          ; ACC = byte from archive
LD         E,A               ; E = byte
;
B_CALL     PagedGet          ;
;
LD         D,A               ; DE = 2 bytes read from
; archive
```
