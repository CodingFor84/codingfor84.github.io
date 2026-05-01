# FindAppDn

Searches for the next application in Flash ROM whose name is alphabetically less than the name in `OP1`.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = the name to find an application less than <br> If searching for all of the application names in descending alphabetical order <br> then this name is either the previous one found or the initial name used to start <br> the search. <br> To initialize the search to find the last application name alphabetically, set <br> (`OP1` + 1) = 0FEh.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | `CA` (carry) = 1 if no application with a lesser name exists. The previous found is the <br> first alphabetically. <br> `CA` (carry) = 0 if an application less than `OP1` was found.
    --- Others:      | `OP1` = application name found if one exists.
Registers destroyed: | ALL
RAM used:            | `OP2`, `OP3`, appSearchPage (two-bytes)

No information about what ROM page the application resides on is returned. To get this information a [FindApp](FindApp) needs to be done.

### Example

A loop that finds all of the application names in descending order.

```asm
    B_CALL ZerroOP1   ; initialize OP1 for 1st search
    LD A,0FEh
    LD OP1+1),A       ; set OP1 = name > any valid
                      ; name

loop:
    B_CALL FindAppDn  ; look for next lesser
                      ; alphabetically
    JR NC, loop       ; jump if found one, go look for
                      ; next one

    RET
```
