# AppInit

Sets system monitor vectors. This routine is used by advanced applications to override the system monitor vector table. This routine should only be used by applications, not ASM programs.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | HL points to monitor vector table.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 contains the variable name Ans.
Registers destroyed: | All

A common use of AppInit is to override the system's putaway vector. This
allows the application to save its state or clean up any flags before shutting
down if the user presses 2nd + OFF or silent link activity is detected during a
system B_CALL [`GetKey`](GetKey).
Monitor vector table format:
VecTab:      DW             CXMainPtr
DW             CXPPutAwayPtr
DW             CXPutAwayPtr
DW             CXRedispPtr
DW             CXErrorEPPtr
DW             CXSizeWindPtr
DB             AppFlagsByte

The application must set all of these pointers to a label somewhere in the
application. If a vector is not used, it must point to a RET statement.
If an application uses AppInit to change the system monitor vectors, it must
perform a B_CALL [`ReloadAppEntryVecs`](ReloadAppEntryVecs) before exiting and also in the
application's putaway routine.
See also [`ReloadAppEntryVecs`](ReloadAppEntryVecs).

### Example

See Chapter 2: "Entering and Exiting an Application Properly" for example putaway code.
