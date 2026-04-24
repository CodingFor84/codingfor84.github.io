# FixTempCnt

Resets pTempCnt back to a input value, and delete all temps with name counters greater than or equal to that value.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | DE = value to pTempCnt to
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | (pTempCnt) = DE <br> All temps created with pTempCnt >= input DE are deleted. For example, if <br> input DE = 5 then temps with counter value 5 or greater $0500 will be deleted. <br> $0600...
Registers destroyed: | All
RAM used:            | pTempCnt

See the Temporary Variables section in Chapter 2. Also, see the [`CleanAll`](CleanAll)
routine.
