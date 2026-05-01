# TwoVarSet

Executes two-variable statistics and regressions.

--|--
Category:            | Statistics
Inputs:              ||
    --- Registers:   | `ACC` = number of arguments input. Must be at least 2. <br> `B` = type of calculation <br> -  0 = LinReg (a+bx) <br> -  1 = ExpReg <br> -  2 = LnReg <br> -  3 = PwrReg <br> -  4 = LinReg (ax+b) <br> -  5 = QuadReg <br> -  6 = CubicReg <br> -  7 = QuartReg <br> -  8 = Med-Med <br> -  9 = 2-Var Stats <br> -  19h = LinRegTTest <br> -  1Ah = Logistic <br> -  1Bh = In use for ANOVA <br> -  1Ch = SinReg
    --- Flags:       | No_Del_Stat, (`IY` + more_flags) = 1 if: <br> Stat results that are not associated with one-variable stats are not to be <br> deleted when this routine executes. <br> Also no Min's, Max's, or Quartiles will be computed. <br> Otherwise: previous statistic results are cleared.
    --- Others:      | If `ACC` = 2 then `OP1` = `Y` - data list name. <br> `FPST` = `X` - data list name. <br> If `ACC` = 3 then `OP1` = frequency list name. <br> `FPST` = `Y` - data list name. <br> `FPS1` = `X` - data list name. <br> If `ACC` = 4 then `OP1` = Name of equation to store RegEq to. <br> `FPST` = frequency list name. <br> `FPS1` = `Y` - data list name. <br> `FPS2` = `X` - data list name <br> List dimensions must match.
