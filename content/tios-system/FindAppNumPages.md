# FindAppNumPages

Finds the number of 16K pages an application uses in archive memory

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | `A` = first page of application
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `A` = first page of application <br> `C` = number of 16K pages the application uses
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | `BC`, `DE`

If an application was not found on the given page, `C` will equal 0.

### Example

```asm
    IN A,(memPageAPort)     ; gets the current memory
                            ; page for app. Make sure
                            ; this is on the first page
                            ; of a multi-page
                            ; application.
    B_CALL FindAppNumPages  ; finds the total number of
                            ; pages the application
                            ; uses in archive memory.
    LD A,C                  ; A = number of pages
```

For multi-page apps, create a routine that will reside on the first page of the application that will return the memory page. i.e., Get_First_Page:

```asm
    IN A,(memPageAPort)  ; get the memory page of
                         ; the first application
                         ; page.
    RET
```
