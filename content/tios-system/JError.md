# JError

Entry point into system error routine. This entry is almost always used in conjunction with an error exception handler. After an error exception handler is tripped and control is returned to an application, the application may choose to modify the error by changing the error to another or most likely removing the GoTo option. This entry point is where the application would B_JUMP to continue on with the error after modifying it. See the Error Handers section in Chapter 2.

--|--
Category:            | Error
Inputs:              ||
    --- Registers:   | ACC bits (0 – 6) = error code <br> ACC bit (7) = 0 for no GoTo option <br> ACC bit (7) = 1 for allowing a GoTo option
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | (errNo) = error code (one-byte) <br> System error is displayed or another error. <br> Exception handler is tripped and the error is suppressed.
Registers destroyed: | All
