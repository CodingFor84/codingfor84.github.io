# FiveExec

Executes functions that have five arguments as input.

 | 
--|--
Category:            | Parser
Inputs:              ||
    --- Registers:   | ACC = function to execute (see table below)
    --- Flags:       | None
    --- Others:      | OP1 = fifth argument <br> FPST = fourth argument (pushed onto FPS fourth) <br> FPS1 = third argument (pushed onto FPS third) <br> FPS2 = second argument (pushed onto FPS second) <br> FPS3 = first argument (pushed onto FPS first)
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = result
Registers destroyed: | All

Checks for valid argument types are done.
The values pushed onto the FPS are removed.
This entry point should only be used if direct access to a particular function is
not available.
Valid arguments can be gotten from the TI-83 Plus Guidebook.

### Example

```asm
                                ; fin(Y1, X, 2, 4, .5);
         LD      HL,Y1name
         RST     rMov9ToOP1     ; OP1 = Y1 name
         B_CALL  PushOP1        ; save to FPST;
         B_CALL  XName          ; OP1 = X var name
         B_CALL  PushOP1        ; push onto FPST, Y1 -> FPS1;
         B_CALL  OP1Set2        ; OP1 = 2
         B_CALL  PushOP1        ; push onto FPST, Y1 -> FPS2,
                                ; X -> FPS1;
         B_CALL  OP1Set4        ; OP1 = 4
         B_CALL  PushOP1        ; ->FPST, Y1->FPS3, X->FPS2,
                                ; 2->FPS1, 4->FPST;
         LD      HL,point5
         RST     rMov9ToOP1     ; OP1 = .5;
         LD      A,OPFmin  1    ; function is fMin(
         B_CALL  FiveExec       ; OP1 = result
Y1Name:  DB      EquObj,tVarEqu,tY1,0,0
Point5:  DB      0,80h,50h,0,0,0,0,0,0
```

**FiveExec equates and functions**

Equate | Function
-|-
OPSeq   |   seq(         
OPQuad  |    fnInt(      
OPFmin  |     fmin(
OPFmax  |   fMax(
