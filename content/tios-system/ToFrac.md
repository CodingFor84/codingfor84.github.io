# ToFrac

Converts a floating-point number to the integer numerator and integer denominator of the equivalent fraction.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = floating-point number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | `CA` (carry) = 0: Success <br> `CA`= 1: Failure.
    --- Others:      | `OP1`: <br> On Failure -- unchanged. <br> On Success -- Numerator (floating-point integer) <br> `OP2`: <br> On Failure -- unchanged. <br> On Success -- Denominator (floating-point integer)
Registers destroyed: | ALL

Also modifies `OP3`, `OP4`, `OP5`, `OP6`. Smallest possible denominator is created. Fails if denominator must be > 999.

### Example

```asm
    LD HL,ExampleNum
    RST rMov9ToOP1
    ; OP1 = 1.25
    B_CALL ToFrac
    ; Convert to fraction form

    ; Carry is now 0 (success)

    ; OP1 now contains: 00h 80h 50h 00h 00h 00h 00h 00h 00h = 5

    ; OP2 now contains: 00h 80h 40h 00h 00h 00h 00h 00h 00h = 4
    LD HL,ExampleNum2
    RST rMov9ToOP1
    ; OP1 = 1.2345678901234
    B_CALL ToFrac
    ; Convert to fraction form
    ; Carry is now 1 (failure)
    ; ExampleNum = 1.25
ExampleNum:    DB 00h, 80h, 12h, 50h, 00h, 00h, 00h, 00h, 00h
    ; ExampleNum2 = 1.2345678901234
ExampleNum:    DB 00h, 80h, 12h, 34h, 56h, 78h, 90h, 12h, 34h
```
