# ThreeExec

Executes functions that have three arguments as input.

--|--
Category:            | Parser
Inputs:              ||
    --- Registers:   | ACC = function to execute (see table below)
    --- Flags:       | None
    --- Others:      | OP1 = third argument <br> FPST = second argument (pushed onto FPS second) <br> FPS1 = first argument (pushed onto FPS first)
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
; row +([A],1,2)
LD                   HL,MatAName
RST                  rMov9ToOP1      ; OP1 = [A] name
B_CALL               PushOP1         ; save to FPST;
B_CALL               OP1Set1         ; OP1 = 1
B_CALL               PushOP1         ; push onto FPST, mat name
; moves to FPS1;
B_CALL               OP1Set2         ; OP1 = 2;
LD                   A,OPRAdd        ; function is row +
B_CALL               ThreeExec       ; OP1 = result, a temp Matrix
; variable
MatAName:    DB                   MatObj,tVarMat,tMatA,0,0
```

**ThreeExec equates and functions**

```
Equate     Function          Equate          Function    Equate        Function

OPPrn      –Prn(             OPIntr          –Int(       OPBinpdf      binompdf(
OPBincdf   binomcdf(         OPIrr           irr(        OPNpv         npv(
OPSum      sum(              OPProd          prod(       OPNormalPdf   normalpdf(
OPRandNrm  randNorm(         OPRandBin       randBin(    OPRandInt     randInt(
OPINormal  invNorm(          OPInstr         inString(   OPNormal      normalcdf(
OPDt       tcdf(             OPFpdf          Fpdf(       Opchi         x–cdf(
OPSubstr   sub(              OPDeriv81       nDeriv(     tEvalF        Eval(
OPRadd     row+(             OPRswap         rowSwap(    OPRmlt        row*(
OPMltRadd  *row+(            OPSolve         solve(
```

> **Note:** For `tEvalF` there are really four inputs but execution still goes through the entry point for three arguments. The Equation name needs to be pushed onto the FPS first, then the second argument and then third, and then the fourth in OP1. This is only valid in Sequential graph mode. The second argument is the start value, the third argument is the end value, the fourth argument is the step size, and a list of results is returned.
