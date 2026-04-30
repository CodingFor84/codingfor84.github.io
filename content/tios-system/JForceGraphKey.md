# JForceGraphKey

Exits the Application and returns to the graph screen with a key to be executed in the graph screen. This should not be used to exit an application if the TI-83 Plus system monitor is closing the application due to link activity or turning off. This routine will be the used in most applications to Close the application and return control to the TI-83 Plus system. Before an application jumps to this entry point it must make certain the systems monitor vectors are set to the Application loader context. See Entering and Exiting an Application Properly.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | ACC = key to execute in the graph screen
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

Only use a B_JUMP with this entry point. This can be use by an application anytime -- the return stack does not need to be at any certain level. This routine will set the stack level back to a safe level. ASM PROGRAMS SHOULD NOT USE THIS ROUTINE TO EXIT BACK TO THE SYSTEM.

### Example

```asm
    Set the monitor vectors to the Application loader and exit the application and
```

enter trace mode.

```asm
Exit_App:
    B_CALL ReloadAppEntryVecs  ; load the monitor vectors
                               ; to App loader

    LD A,kTrace
    B_JUMP JForceGraphKey      ; exit the app enter trace
                               ; mode
```
