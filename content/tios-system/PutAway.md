# PutAway

Force application to be put away.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Application is terminated.
Registers destroyed: | ALL

Applications should not use this routine for normal exit code.  Applications should only use this entry point as part of putaway code in "Stand-Alone with Putaway Notification" mode.  See Chapter 2: "Entering and Exiting an Application Properly".

### Example

```asm
AppPutAway:


                                  ; Application gets itself ready for terminating by cleaning any system flags
                                  ; or saving any information it needs to.

    RES plotLoc, (IY+plotFlags)   ; draw to display & buffer
    RES textWrite, (IY+sGrFlags)  ; small font written to
                                  ; display
                                  ; This next call resets the monitor control vectors back to the App Loader

    B_CALL ReloadAppEntryVecs     ; App Loader in control of
                                  ; monitor

    LD (IY+textFlags),0           ; reset text flags

                                  ; This next call is done only if application used the Graph Backup Buffer

    B_CALL SetTblGraphDraw

                                  ; Need to check if turning off or not, the following flag is set when
                                  ; turning off:

    BIT MonAbandon,(IY+monFlags)  ; turning off ?
    JR NZ, TurningOff             ; jump if yes

                                  ; if not turning off then force control back to the home screen

                                  ; note: this will terminate the link activity that caused the application
```
