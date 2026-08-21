---
title: Function Evaluation
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "118-119"
printedPages: "108-109"
section: Function Evaluation
pageCoverage: "118-119 full; Temporary Variables starts on 120"
inTextPageRefs:
  - "See the TI-83 Plus Graphing Calculator Guidebook for more information."
  - "See the Error Handling section in this chapter"
  - "will be explained later in this section"
possibleTypos:
  - "two floating-points numbers"
  - "y1Name vs Y1"
  - "ErrorHan in AppOnErr vs label ErrorHan:"
---

# Function Evaluation

Applications may need to evaluate (parse in TI-83 Plus terminology) functions (equations). Using the TI-83 Plus, equations can only contain functions that return values. Programming commands and other commands that do not return a result to **`Ans`** are not valid in expressions, and therefore can only be executed from a program variable. See the TI-83 Plus Graphing Calculator Guidebook for more information.

Parsing an equation is done to return the value of the equation with the current value of the variables that are contained in it.

Equations can only be parsed if they are stored in an equation variable, an `EquObj` data type — for example `Y1`, `Xt1`, or a temporary equation variable.

Errors can be generated during parsing. If this occurs, the system error context will take over and in most cases, cause the application to be shut down. Applications should install error handlers before parsing equations in order to stop the system error context from activating.

See the Error Handling section in this chapter for further information.

### Parse Routine

|-|-|
| **`ParseInp`** | executes an equation or program stored in a variable. |
| Inputs: | `OP1` equals the name of equation to parse
| Outputs: | `OP1` equals the result if no error was reported. The output can be any numeric data type including strings. If the result returned from the parser is: \
| | - `RealObj` then `OP1` equals the result — a floating-point number. | \
| | - `CplxObj` then `OP1`/`OP2` equals the result — two floating-points numbers. \
| | - `ListObj`, `CListObj`, `MatObj`, or `StrngObj` then the name of a variable that contains the result data is returned in `OP1`, a temporary system variable. Use of temporary variables returned by the parser will be explained later in this section. \
| | - The parser can create temporary variables even if a temporary variable is not returned as the result.

For example, parse the graph equation `Y1` and store the answer in `Y`. Install an error handler around the parsing and the storing routine to catch any errors. RET `CA` = 0 if OK, else ret `CA` = 1.

```asm
    LD      HL,y1Name
    RST     rMov9ToOP1      ; OP1 = Y1 name
;
    AppOnErr ErrorHan       ; error handler installed
;
    B_CALL  ParseInp        ; parse the equation
;
; returns if no error
;
    B_CALL  CkOP1Real       ; check if RealObj
    JR      Z,storit        ; if a RealObj, try to store to Y
;
    AppOffErr               ; remove the error handler
;
; come here if any error was detected
; error handler is removed when the error occurred
;
ErrorHan:

    B_CALL  CleanAll        ; remove temps if any
    SCF                     ; set CA flag to signal failure
    RET
;
storit:
;
    B_CALL  StoY            ; store to Y, ret if no error, else
                            ; ErrorHan
;
    AppOffErr               ; remove error handler
;
    B_CALL  CleanAll        ; remove temps if any
    CP      A               ; CA = 0 for no error
    RET
;
y1Name:
    DB      EquObj, tVarEqu, tY1, 0
```
