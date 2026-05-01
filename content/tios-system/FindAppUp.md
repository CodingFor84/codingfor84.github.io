# FindAppUp

Searches for the next application in Flash ROM whose name is alphabetically greater than the name in `OP1`.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = the name to find an application greater than <br> If searching for all of the application names in ascending alphabetical order <br> then this name is either the previous one found or the initial name used to start <br> the search. <br> To initialize the search set `OP1` = all 0's with a system call to [ZeroOP1](ZeroOP1).
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | `CA` (carry) = 1 if no application with a greater name exists. The previous found is the <br> last alphabetically. <br> `CA` (carry) = 0 if an application greater than `OP1` was found
    --- Others:      | `OP1` = application name found if one exists
Registers destroyed: | ALL
RAM used:            | `OP2`, `OP3`, appSearchPage (two-bytes)

No information about what ROM page the application resides on is returned. To get this information a [FindApp](FindApp) needs to be done.

### Example

A loop that finds all of the application names in ascending order.

```asm
    B_CALL ZerroOP1   ; initialize OP1 for 1st search
loop:
    B_CALL FindAppUp  ; look for next higher
                      ; alphabetically
    JR NC, loop       ; jump if found one, go look for
                      ; next one

    RET
```
