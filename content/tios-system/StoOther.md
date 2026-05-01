# StoOther

General purpose routine that stores data to user created variables that are not of type [ProgObj](ProgObj), [GDBObj](GDBObj), [GroupObj](GroupObj), [AppObj](AppObj) or [PictObj](PictObj).

Also, this routine should not be used to store to system variables such as `Xmin`.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = name and type of variable to store to. <br> (`OP1`) = data type, followed by the name. <br> `FPST` = data to store if not storing to [CplxObj](CplxObj) <br> `FPS1`/`FPST` = data to store if storing to [CplxObj](CplxObj) <br> If the variable storing to is [RealObj](RealObj) or [CplxObj](CplxObj), then the data storing CANNOT <br> be another variable. The FPS must contain the literal data stored. <br> If the variable storing to is not [RealObj](RealObj) or [CplxObj](CplxObj), then the data storing MUST <br> be another variable. This variable can either be user created or a temporary <br> variable returned by the parser after executing an expression. <br> If the variable storing to is already created, then it must reside in RAM and not <br> the archive.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | Both the graph and the table can be marked dirty if the variable stored to was <br> used in a graph equation.
    --- Others:      | Error if the data is not the correct type to be stored to the variable -- for <br> example, store list data to a matrix. <br> Error if the variable storing to is archived. <br> Error if not enough memory. <br> If no errors: <br> If the variable storing to was not created on input, this routine will create it. <br> Data stored to the variable. <br> `OP1`/`OP2` = data that was stored. <br> The data is removed from the FPS.
Registers destroyed: | ALL

See the [StoSysTok](StoSysTok) routine. See Chapter 2 for Error Handlers and Floating Point Stack.

### Example

Store list `L1` to list `L3`.

```asm
    LD HL,L1name
    B_CALL Mov9ToOP1   ; OP1 = L1 name
    B_CALL PushRealO1  ; FPST = L1 name

    LD A,tL3           ; token for L3
    LD (OP1+2),A       ; change OP1 to L3 name

    B_CALL StoOther    ; store L1 -> L3
    RET

L1name:
    DB ListObj,tVarLst,tL1,0
```
