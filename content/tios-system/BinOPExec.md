# BinOPExec

Executes functions that have two arguments as inputs.

--|--
Category:            | Parser
Inputs:              ||
    --- Registers:   | ACC = function to execute (see table below)
    --- Flags:       | None
    --- Others:      | OP1 = second argument <br> FPST = first argument (Floating Point Stack Top), see example
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = result
Registers destroyed: | All

Checks for valid argument types are done.
The values pushed onto the FPS are removed.
This entry point should only be used if direct access to a particular function is
not available.
It can also be used in cases of mixed argument types. Like the example below
where a real is added to a list.
Valid arguments can be obtained from the TI-83 Plus Guidebook.

### Example

.5 + L1

```asm
LD         HL,Point5
RST       rMov9ToOP1      ; OP1 = .5
B_CALL    PushOP1         ; OP1 -> FPST, or OP1/OP2 is
; complex number
;
LD         HL,L1name
RST       rMov9ToOP1      ; OP1 = L1 name
;
LD        A,OPAdd         ; function is addition
B_CALL    BinOPExec       ; OP1 = result of .5 + L1
L1name:            DB        RListobj,tVarLst,tL1,0,0
```

**BinOPExec equates and functions**

```
Equate           Function    Equate     Function     Equate       Function

OPBal            bal(        OPSum      sum(         OPProd       prod(
OPBinCdf         binomcdf(   OPBinPdf   binompdf(    OPIrr        irr(
OPFinNom         >Nom(       OPFinEff   >Eff         OPFinDbd     dbd(
OPRandNrm        randNorm(   OPstDev    stdDev(      OPVariance   variance(
OPPrn            –Prn(       OPIntr     –Int(        OPRandBin    randBin(
OPNormalPdf      normalpdf(  OPINormal  invNorm(     OPNormal     normalcdf(
OPPoiPdf         poissonpdf( OPPoiCdf   poissoncdf(  OPGeoCdf     geometcdf(
OPGeOPdf         geometpdf(  OPChiPdf   x–pdf(       OPTpdf       tpdf(
OPAdd            +           OPSub      -            OPMult       *
OPDiv            /           OPPower    ^            OPXroot      x–y
OPEq             =           OPRound2   round(       OPConst      Fill(
OPAug            augment(    OPMax      max(         OPMin        min(
OPLcm            lcm(        OPGcd      gcd(         tEvalF       u(beg,end
tMedian          median(     tMean      mean(        OPRandInt    randInt(
OPAnd            and         OPOr       or           OPXor        xor
OPNcr            nCr         OPNpr      nPr          OPLt         <
OPLe             <=          OPGt       >            OPGe         >=
OPRand1          randM(      OPInstr    inString(    OPPxtst      Pxl-Test(
OPRtOPr          R>Pr(       OPRtOPo    R>P–(        OPPtorx      P>Rx(
OPPtoRy          P>Ry(
```

> **Note:** For `tEvalF` there are really three inputs but execution still goes through the entry point for two arguments. The Equation name needs to be pushed onto the FPS first, then the second argument and the third in OP1. This is only valid in Sequential graph mode. The second argument is the start value, the third argument is the end value, and a list of results is returned.
