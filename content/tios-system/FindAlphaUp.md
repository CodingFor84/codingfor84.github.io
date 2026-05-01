# FindAlphaUp

This is used to search the symbol table, for all of the variables of a certain type, alphabetically in ascending order.

Each call to this routine returns the next variable name following the one input in `OP1`.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = variable name to find the next after, usually output from the last call to <br> this routine. <br> (`OP1`) must have the type of variable searching for set. <br> The name input in order to have the very first name for a certain type varies by <br> the variable's type: <br> Real, Complex, Programs, AppVars, Group Vars: <br> `OP1`       +1    +2        +3   +4  +5  +6     +7   +8 <br> Object    00    ?         ?    ?   ?   ?      ?    ? <br> Type <br> All other types: <br> `OP1`        +1            +2    +3   +4   +5   +6 +7    +8 <br> Object    variable       0FFh  ?    ?    ?    ?  ?     ? <br> Type      token
Outputs:             ||
    --- Registers:   | If a next variable name is found then: <br> `HL` = pointer to the symbol table entry of the variable found
    --- Flags:       | `CA` (carry) = 0 if a next variable name was found <br> `CA` = 1 if no next variable name exists
    --- Others:      | If a next variable name is found then: <br> `OP1` and `OP3` = the variable name found <br> Otherwise: <br> `OP1` = variable name input
Registers destroyed: | ALL
RAM used:            | `OP2`, `OP3` <br> `upDownPtr` -- two byte pointer

[ProgObj](ProgObj), [ProtProgObj](ProtProgObj) and [TempProgObj](TempProgObj) are grouped together. [ListObj](ListObj) and [CListObj](CListObj) are grouped together. [NewEquObj](NewEquObj) and [EquObj](EquObj) are grouped together. 

See also: [FindAlphaDn](FindAlphaDn), [SrchVLstUp](SrchVLstUp), [SrchVLstDn](SrchVLstDn)

### Example

Find all of the lists that are currently created, search alphabetically in ascending order.

```asm
FindLists:
    B_CALL ZeroOP1
    LD A,ListObj
    LD (OP1),A          ; looking for a list
    LD A,tVarLst        ; list designator token
    LD (OP1+1),A
    LD A,0FFh           ; set name to FFh, so that the
                        ; first list alphabetically is
                        ; found
    LD (OP1+1),A
FindLoop:
    B_CALL FindAlphaUp  ; see if find another list name
    RET C               ; return if no more list names
                        ; not found yet

                        ; OP1 = next list name

    JR FindLoop         ; find next using one just found
                        ; as input
```
