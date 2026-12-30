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

## Calling `ParseInp` from a Parser Hook (TI-BASIC Programs)

Two TI-OS quirks show up as soon as a Flash App or parser hook runs a TI-BASIC program through `B_CALL ParseInp`:

### `Stop` bypasses `APP_PUSH_ERRORH` and crashes

When a TI-BASIC program executes `Stop` (`tStop`, `$D9`) inside `ParseInp`, TI-OS exits the parser without invoking your `APP_PUSH_ERRORH` handler and without returning to the instruction after `B_CALL ParseInp`. That leaves a stale error-handler frame on the stack and causes a crash / RAM reset.

To exit cleanly, set a private flag while your `ParseInp` call is active and intercept `Stop` inside your parser hook:

- TI-OS invokes the parser hook for program-control tokens (`$CE`–`$EA`, starting at `tIf = $CE`) with **`A = 2`** and **`B = token - tIf`**. For `Stop`, **`B = tStop - tIf` (`$0B`)**.
- When `A = 2`, `B = $0B`, and your active flag is set, throw an unused private error code via `ld a, 80h | 7Fh` followed by `B_JUMP JError`.
- TI-OS unwinds all nested `If`/`For`/`While`/`Repeat` and subprogram parser stacks straight back to your `APP_PUSH_ERRORH` handler. There, recognize `7Fh`, clean up any temporary programs, clear `numOP1` (`res numOP1,(iy+ParsFlag2)`) so TI-OS prints `Done`, and return with `NZ` (`or 1 \ ret`).

### Preserving `OP1`/`OP2` for final-expression auto-display

Although the SDK table above notes that programs don't return a value to general callers, TI-OS **does** leave a TI-BASIC program's final expression in `OP1` + `OP2` (`$8478`–`$848D`, 22 bytes) with `numOP1` (bit 0 of `(iy+ParsFlag2)`, `$89F7`) set when `ParseInp` finishes normally. If your parser hook returns `NZ` with those bytes intact, the homescreen automatically displays the final value (numbers, strings, lists) and updates `Ans` — just like an unarchived program.

If your hook copies an archived program into a temporary RAM program and deletes that temporary program after `ParseInp` (via `rst 20h` and `B_CALL DelVarArc`), the deletion clobbers `OP1` with the temp program name and forces TI-OS to print `Done` instead. Save `OP1`, `OP2`, and `(iy+ParsFlag2)` on the stack across temp-program cleanup to keep final-expression display working.
