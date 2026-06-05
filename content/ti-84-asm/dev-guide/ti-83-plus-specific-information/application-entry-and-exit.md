---
title: Application Entry and Exit
chapterNumber: 2
sourcePages: "115-120"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# Entering and Exiting an Application Properly

Applications must follow specific startup and exit conventions so that the system state (memory, display, flags, etc.) is left clean for the user or other apps.

See the flow diagrams (use the pdf-render.sh + pdf-crop-diagram.sh scripts on the relevant reader pages for clean diagram-only PNGs; full-page renders are archived in images/full-pages/):

- Fig. 2.16: Control Flow (embedded or described in source)
- ![Fig. 2.17: Event Sequence](../images/fig-2-17-event-sequence.png)
- Fig. 2.18: Application Loader Process (see source render for the diagram)

The state monitor passes control to the TI-83 Plus application loader which sets the monitor’s control vectors for key presses, partial put aways, full put aways, window resizing, redisplay, and error.

The application now has three choices in which type of environment it will run in – Stand-alone, Stand-alone with Put Away notification, and Monitor driven (not covered in this release).

## Stand-alone

The application handles all key inputs itself and does not need access to the TI-83 Plus menu system.

The application will also not be notified if the user turns the unit off. This means that no data, not already saved in a variable, will be lost when the unit turns off. The application is terminated with no notice.

::: info Note
Turning off can occur only if the GetKey routine is used directly by an application, or if a system routine called by the application uses GetKey.
:::

The application terminates without notice if link activity is detected while waiting for a key.

### Start-up Code

No special code is necessary at the start of execution.

### Exit Code

For stand-alone, the application should follow its own clean exit (see the System Routine Documentation and examples for common exit patterns such as forcing to home screen or returning control cleanly).

## Stand-alone with Put Away Notification

For apps that need notification when the user "puts them away" (switches away).

### Start-up Code

(Applications that want Put Away notification typically install vectors during startup; see the full header and branch table setup in the source PDF for multi-page apps and the App header format.)

### Put Away Code

This code should not be used when the application terminates on its own. An application should follow the Stand-alone example to exit without the monitor initiating the termination.

```asm
AppPutAway:
;
;
; Application gets itself ready for terminating by cleaning any system flags
; or saving any information it needs to.
;
              RES        plotLoc, (IY+plotFlags)    ; draw to display & buffer
              RES        textWrite, (IY+sGrFlags)   ; small font written to
                                                    ; display
; This next call resets the monitor control vectors back to the App Loader
;
              B_CALL      ReloadAppEntryVecs         ; App Loader in control of
                                                     ; monitor
;
              LD          (IY+textFlags),0           ; reset text flags
;
; This next call is done only if application used the Graph Backup Buffer
;
              B_CALL      SetTblGraphDraw
;
; Need to check if turning off or not, the following flag is set when
; turning off:
;
              BIT         MonAbandon,(IY+monFlags)   ; turning off ?
              JR          NZ, TurningOff             ; jump if yes
;
; if not turning off then force control back to the home screen
;
; note: this will terminate the link activity that caused the application
; to be terminated.
;
              LD          A, iall                    ; all interrupts on
              OUT         (intrptEnPort), A
              B_CALL      LCD_DRIVERON               ; turn on LCD
              SET         onRunning, (IY+onFlags)    ; on interrupt running
              EI                                     ; enable interrupts

                     B_JUMP   JForceCmdNoChar            ; force to home screen
;
TurningOff:
                     B_JUMP   Putaway                    ; force App loader to do its
                                                         ; put away
```

This section is critical for Flash apps. Incorrect entry/exit is a common source of crashes or memory leaks after the app returns control to the OS.

Applications should also ensure proper header setup (see source for the exact App header fields, certificate, and branch table for multi-page apps).
