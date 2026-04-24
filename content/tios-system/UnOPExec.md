# UnOPExec

Executes functions that have one argument as the input.

--|--
Category:            | Parser
Inputs:              ||
    --- Registers:   | ACC = function to execute (see table below)
    --- Flags:       | None
    --- Others:      | OP1 = argument
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = result
Registers destroyed: | All

This entry point should only be used if direct access to a particular function is
not available.
It is also useful to use this entry point when arguments are not simply real
numbers. See example below.
Valid arguments can be obtained from the TI-83 Plus Guidebook.

### Example

```asm
; sin(L1)
LD           HL,L1name
RST          rMov9ToOP1     ; OP1 = L1 name;
LD           A,OPSin        ; function is addition
B_CALL       UnOPExec       ; OP1 = result of sin(L1) a
; temp list variable
L1name:       DB           RListObj,tVarLst,tL1,0,0
```

**UnOPExec equates and functions**

```
Equate        Function       Equate       Function   Equate     Function

OPLog         log(           OPTenX       10^X(      OPLn       ln(
OPEtoX        e^X(           OPNot        not(       OPSin      sin(
OPAsin        sin-1(         OPCos        cos(       Pacos      cos-1(
OPTan         tan(           OPAtan       tan-1(     OPSinh     sinh(
OPAsinh       sinh-1(        OPCosh       cosh(      OPAcosh    cosh-1(
OPTanh        tanh(          OPAtanh      tanh-1(    OPInverse  recipricol
OPDet         det(           OPSqroot     Sqrt       OPSquare   ^2
Opnegate      (-)            OPIpart      iPart(     OPFpart    fPart(
OPIntgr       int(           tEvalF       y#(value   OPConj     conj(
OPFact        !              OPAbs        abs(       OPIdent    identity(
OPTranspose   mat transpose  OPSum        sum(       OPProd     prod(
OPMin         min(           OPMax        max(       OPTofrac   >Frac
OPReal        real(          OPImag       Imag(      OPAngle    angle(
OPExpr        expr(          OPRound2     round(     OPLength   length(
OPCube        ^3             OPCbrt      –           OPDim      dim(
OPRad         ^r             OPDeg       –           tMean      mean(
tMedian       median(        OPRef        ref(       OPRref     rref(
OPCumSum      cumSum(        OPNormalPdf  normalPdf( OPInormal  invNorm(
OPDeltalst    -List(         OPBal        bal(       OPStdev    stdDev(
OPVariance    variance(      OPRand       rand
```

> **Note:** For `tEvalF` there are really two inputs but execution still goes through the entry point for one argument. The Equation name needs to be pushed onto the FPS first, and the second argument in OP1. This is valid in all graph modes. The second argument is the value to evaluate at.
