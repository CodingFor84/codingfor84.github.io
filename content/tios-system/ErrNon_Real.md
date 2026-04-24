# ErrNon_Real

In Real mode, the result of a calculation yielded a complex result. This error is not returned during graphing. The TI-83 Plus allows for undefined values on a graph.

--|--
Category:            | Error
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None

The error system will take over and report the error to the screen. Any
application that was executing at that time will be aborted.

### Example

```asm
B_JUMP      ErrNon_Real
```
