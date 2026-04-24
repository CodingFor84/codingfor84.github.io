# FourExec

Executes functions that have four arguments as input.

--|--
Category:            | Parser
Inputs:              ||
    --- Registers:   | ACC = function to execute (see table below)
    --- Flags:       | None
    --- Others:      | OP1 = fourth argument <br> FPST = third argument (pushed onto FPS third) <br> FPS1 = second argument (pushed onto FPS second) <br> FPS2 = first argument (pushed onto FPS first)
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = result
Registers destroyed: | All

Checks for valid argument types are done.
The values pushed onto the FPS are removed.
This entry point should only be used if direct access to a particular function is
not available.
Valid arguments can be obtained from the TI-83 Plus Guidebook.

### Example

```asm
; nDeriv(Y1, X, 2, .5);
LD                HL,Y1Name
RST               rMov9ToOP1     ; OP1 = Y1 name
B_CALL            PushOP1        ; save to FPST;
B_CALL            XName          ; OP1 = X var name
B_CALL            PushOP1        ; push onto FPST, Y1 -> FPS1;
B_CALL            OP1Set2        ; OP1 = 2
B_CALL            PushOP1        ; push onto FPST, Y1 -> FPS2,
; X -> FPS1;
LD                HL,point5
RST               rMov9ToOP1     ; OP1 = .5;
LD                A,OPDeriv81    ; function is nDeriv
B_CALL            FourExec       ; OP1 = result
Y1Name:     DB                EquObj,tVarEqu,tY1,0,0
Point5:     DB                0,80h,50h,0,0,0,0,0,0
```

**FourExec equates and functions**

```
Equate         Function     Equate       Function    Equate       Function

OPNpv          npv(         OPNormal     normalcdf(  OPMltRadd    *row+(
OPSeq          seq(         OPQuad       fnInt(      OPDeriv81    nDeriv(
OPSolve        solve(       OPFmin       fMin(       OPFmax       fMax(
OPDf           Fcdf(
```
