# Rcl_StatVar

Recalls a statistic result variable to OP1.

--|--
Category:            | Statistics
Inputs:              ||
    --- Registers:   | ACC = stat variable to recall token value. These are listed in the TI83plus.inc <br> file.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = stat variable value, floating-point number
Registers destroyed: | All but the ACC.

The statistic variables are validated by running a regression or one/two
variable statistic commands.
This routine does not check that the statistic variables are valid. Recalling
one when not valid may result in random values.

### Example

Recall statistic result variable X mean, assume statistic have been computed.

```asm
LD           A,tXMean            ; token value for XMean
B_CALL       Rcl_StatVar         ; recall contents to OP1
```
