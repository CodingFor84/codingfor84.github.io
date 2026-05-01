# ReloadAppEntryVecs

Sets the system monitor vector table to the Application loader context.

This routine is used by advanced applications that override the system monitor vector table. This routine should be called by the application just before exiting.

This routine should only be used by applications, not ASM programs.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Monitor system vectors are now set to the application loader.
Registers destroyed: | ALL

### Example

Assume we have an application that overrode the monitor vectors and our application is exiting because the user pressed the [Quit] key.

```asm
ChkForQuit:
    CP kQuit                   ; quit key?
    JR NZ,notQuit              ; jump if no

    B_CALL ReloadAppEntryVecs  ; restore monitor to
                               ; application loader
    B_JUMP JForceCmdNoChar     ; switch to the home
                               ; screen
```
