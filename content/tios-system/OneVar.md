# OneVar

Executes one-variable statistics.

--|--
Category:            | Statistics
Inputs:              ||
    --- Registers:   | ACC = number of arguments input
    --- Flags:       | No_Del_Stat, (IY + more_flags) = 1 if: <br> Stat results that are not associated with one-variable stats are not to be <br> deleted when this routine executes. <br> Also no Min's, Max's, or Quartiles will be computed. <br> Otherwise: previous statistic results are cleared.
    --- Others:      | If ACC = 1 then OP1 = data list name. <br> If ACC = 2 then OP1 = frequency list name. <br> FPST = data list name. <br> Dimensions must match if two arguments.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | statANSDISP, (IY+statFlags) = 1
    --- Others:      | If no errors then one-variable stat output variables are updated.
Registers destroyed: | All

If the input lists have a formula associated with them this routine will not
execute it and update the list values. This must be done by the calling
routine.
See [`Find_Parse_Formula`](Find_Parse_Formula).

### Example

Run one-variable stats on data list L1 and freq. list L2.

```asm
LD        HL,L1name
RST       rMov9ToOP1          ; OP1 = L1
RST       rPushRealO1         ; data ->FPST
;
LD        HL,L2name
RST       rMov9ToOP1          ; OP1 = L2
;
B_CALL    OneVar              ; execute 1-variable stats
;
RET
L1name:      DB        ListObj,tVarLst,tL1,0,0
L2name:      DB        ListObj,tVarLst,tL2,0,0
```
