# FindAlphaDn

This is used to search the symbol table, for all of the variables of a certain type, alphabetically in descending order.

Each call to this routine returns the variable name preceding the one input in `OP1`.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = variable name to find the previous before, usually output from the last <br> call to this routine. <br> (`OP1`) must have the type of variable searching for set. <br> The name input in order to have the very last name for a certain type varies by <br> the variable's type: <br> Real, Complex, Programs, AppVars, Group Vars: <br> `OP1`       +1       +2  +3       +4   +5  +6    +7   +8 <br> Object    0FEh     ?   ?        ?    ?   ?     ?    ? <br> Type <br> All other types: <br> `OP1`       +1          +2         +3   +4   +5  +6 +7    +8 <br> Object    variable    0FEh       ?    ?    ?   ?  ?     ? <br> Type      token
Outputs:             ||
    --- Registers:   | If a previous variable name is found then: <br> `HL` = pointer to the symbol table entry of the variable found
    --- Flags:       | `CA` (carry) = 0 if a previous variable name was found <br> `CA` = 1 if no previous variable name exists
    --- Others:      | If a previous variable name is found then: <br> `OP1` and `OP3` = the variable name found <br> Otherwise: <br> `OP1` = variable name input
Registers destroyed: | ALL
RAM used:            | `OP2`, `OP3` <br> `upDownPtr` -- two byte pointer

[ProgObj](ProgObj), [ProtProgObj](ProtProgObj), and [TempProgObj](TempProgObj) are grouped together. [ListObj](ListObj) and [CListObj](CListObj) are grouped together. [NewEquObj](NewEquObj) and [EquObj](EquObj) are grouped together. 

See also: [FindAlphaUp](FindAlphaUp), [SrchVLstUp](SrchVLstUp), [SrchVLstDn](SrchVLstDn)

### Example

Find all of the programs that are currently created, search alphabetically in descending order.

```asm
FindPrograms:
    B_CALL ZeroOP1
    LD A,ProgObj
    LD (OP1),A          ; looking for a list
    LD A,0FEh           ; name = FEh, so the last
                        ; program alphabetically is
                        ; found
    LD (OP1+1),A
FindLoop:
    B_CALL FindAlphaDn  ; see if find another program
                        ; name
    RET C               ; return if no more program
                        ; names found yet

                        ; OP1 = next list name

    JR FindLoop         ; find previous using one just
                        ; found as input
```
