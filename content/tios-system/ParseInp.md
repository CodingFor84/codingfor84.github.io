# ParseInp

Executes an equation or program stored in a variable.

--|--
Category:            | Parser
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = name of equation or program to execute
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | If executed an equation, then `OP1` and Ans contain the result. <br> If executed a program, then no result is returned. <br> Errors will be generated during parsing -- to avoid them from being displayed, <br> install an error handler before parsing.
Registers destroyed: | ALL

See the Parsing Function, Temporary Variables section in Chapter 2 for further information.

### Example

Parse the graph equation y1 and store the answer in Y. Install an error handler around the parsing and the storing to catch any errors. `RET` `CA` (carry) = 0 if OK, else `RET` `CA` (carry) = 1.

```asm
    LD HL,y1Name
    RST rMov9ToOP1     ; OP1 = y1 name

                       ; if an error while parsing go to this label
    AppOnErr ErrorHan  ; error handler installed,
                       ; (macro)

    B_CALL ParseInp    ; execute the equation

                       ; returns if no error

    B_CALL CkOP1Real   ; check if RealObj
    JR Z,storit        ; jump if it is real

    AppOffErr          ; remove the error handler

                       ; come here if any error was detected
                       ; error handler is removed when the error occurred

ErrorHan:
    B_CALL CleanAll    ; clean any temp vars created by
                       ; parser
    SCF                ; CA = 1 signals failure
    RET

storit:
    B_CALL StoY        ; store to Y, RET if no error,
                       ; else ErrorHan

    AppOffErr          ; remove error handler

    B_CALL CleanAll    ; clean any temp vars created by
                       ; parser

    CP A               ; CA = 0 for no error
    RET

y1Name:
    DB EquObj,tVarEqu,tY1,0,0
```
