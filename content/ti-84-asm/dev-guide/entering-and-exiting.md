---
title: Entering and Exiting an Application Properly
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "125-130"
printedPages: "115-120"
section: Entering and Exiting an Application Properly
pageCoverage: "125-130 full"
flags:
  - "Heading confirmed on PDF 125 (printed 115); TOC printed 115 / checked 125. Cluster is 6 pages (under 8); Stand-alone, Stand-alone with Put Away Notification, and Put Away Code are in this file. Stopped before Chapter 3 title (PDF 131)"
  - "Gold size-24 heads Stand-alone and Stand-alone with Put Away Notification shipped as H2. Blue size-21 Start-up Code (twice), Exit Code, and Put Away Code shipped as H3 (same style as other blue heads; Put Away Code is not gold H2)"
  - "How is the application notified? is black Arial bold body (size 17), not a colored heading — shipped as a bold run-in on its own line"
  - "dump_table_grid found no boxed tables on 125-130 (header/footer rules; page 125/127 Note boxes; page 125/126/128 figure outlines)"
  - "pdfimages -list empty on 125-130. Fig. 2.16 crop --bbox 90,157,145,223; Fig. 2.17 --bbox 95,325,175,400; Fig. 2.18 --bbox 100,115,380,330 (letter media box). Captions in the SVGs, not restated. Fig. 2.16 --suggest included the paragraph above the ovals"
  - "pdftotext extra indent on page-130 B_JUMP lines is Distiller wrap; XML left 270 same as other opcodes — shipped at 4 spaces"
  - "Code comment note: on PDF 130 is Courier bold; shipped as plain ; note: inside the fence (no Markdown in fences)"
  - "AppInit comment is a separate XML run at left 497, not glued to the operand"
  - "Symbol-font bullets written as Markdown -"
  - "Extra Distiller spaces after TI-83 Plus stripped"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
  - "config.ts sidebar not updated (explicit instruction)"
possibleTypos:
  - "Fig. 2.27 shows"
  - "this release )"
  - "Information that is sent out by the system monitor include"
  - "AppPutaway vs AppPutAway"
  - "apps termination"
---

# Entering and Exiting an Application Properly

The state monitor passes control to the TI-83 Plus application loader which sets the monitor’s control vectors for key presses, partial put aways, full put aways, window resizing, redisplay, and error.

![Fig. 2.16: Control Flow](images/fig-2-16-control-flow.svg)

The application now has three choices in which type of environment it will run in:

1. Stand-alone
2. Stand-alone with Put Away notification
3. Monitor driven (not covered in this release)

## Stand-alone

The application handles all key inputs itself and does not need access to the TI-83 Plus menu system.

The application will also not be notified if the user turns the unit off. This means that no data, not already saved in a variable, will be lost when the unit turns off. The application is terminated with no notice.

::: info Note:
Turning off can occur only if the **`GetKey`** routine is used directly by an application, or if a system routine called by the application uses **`GetKey`**.
:::

The application terminates without notice if link activity is detected while waiting for a key.

### Start-up Code

No special code is necessary at the start of execution.

### Exit Code

The application wants to terminate and return to normal TI-83 Plus operations. Some of the calls in this sequence are not always needed — see the comments.

The following sequence exits the application cleanly even if the hardware stack is not at the same level upon entry to the application. The stack is reset by the system.

```asm
ExitCode:
    LD      (IY+textFlags),0    ; reset text flags
;
; This next call is done only if application used the Graph Backup Buffer
;
    B_CALL  SetTblGraphDraw
;
    B_CALL  ReloadAppEntryVecs ; make sure Application Loader set
;
    B_JUMP  JForceCmdNoChar     ; force to home screen
```

Fig. 2.27 shows the sequence of events once the application executes the `B_JUMP` to **`JForceCmdNoChar`** instruction.

![Fig. 2.17: Event Sequence](images/fig-2-17-event-sequence.svg)

## Stand-alone with Put Away Notification

An application can be notified when the monitor wants the application to terminate. Terminating events include: turning off, a system error was generated and the user chose the quit option, and silent link was activated and closed the application. All of these events are detected while waiting for a key press in the **`GetKey`** routine.

An application would want to be notified for a variety of reasons.

- An application needs to save its state before being closed down so that the next time it is run it can restore the state it was last in.
- An application may want to delete some variables it has created for temporary use while executing.
- An application may have an edit open that it needs to take care of.
- An application may want to inform the user of some options that are available when being shut down.
- An application may have modified some system flags that need to be set back to their normal state such as disabling APD or enabling lower case alpha entry.

::: info Note:
The Put Away cannot be stopped by the application. Once notified by the monitor, the application must terminate.
:::

**How is the application notified?**

If an application needs to be notified when it is being closed down by the system, it must change the system monitor vectors.

Only applications that are extensively integrated with the TI-83 Plus system need to use the monitor. These types of applications are currently not fully supported by this document. However, the level of support provided allows the application to receive notification of the application being shut down.

The monitor vectors control the flow of information to the context that is in control at a given time. A context loads the monitor vectors with pointers to its handling routines. Information that is sent out by the system monitor include key presses, partial put aways, full put aways, window size changes, and error recovery. Normally there is a separate handler for each of these events.

When an application is executing, the current context in control is the Application Loader as noted in the figure below.

![Fig. 2.18: Application Loader Process](images/fig-2-18-application-loader-process.svg)

An application must change the monitor vectors so that any information sent by the monitor, is sent directly to the application.

### Start-up Code

These lines of code must be at the beginning of the application.

```asm
;
    LD      HL,AppVectors
    B_CALL  AppInit             ; Apps monitor control vectors written
;
; all of the vectors are set to a ‘RET’ instruction in the App except
; for the ‘Put Away’ vector which is set to the routine to handle the
; Put Away in the App.
;
;
```

This is the rest of the application code.

```asm
Dummy:
    RET
;
; Table of vectors loaded into monitor control vectors
;
AppVectors:
    DW      Dummy               ; set this vector to a ‘RET’ instruction
    DW      Dummy               ; set this vector to a ‘RET’ instruction
    DW      AppPutaway          ; set this vector to Apps Put Away
                                ; routine
    DW      Dummy               ; set this vector to a ‘RET’ instruction
    DW      Dummy               ; set this vector to a ‘RET’ instruction
    DW      Dummy               ; set this vector to a ‘RET’ instruction
    DB      appTextSaveF        ; system flag, this is a normal setting
```

Now the application is connected to the system monitor through the system monitor vectors. If the monitor were allowed to be in control then all of the information it sends to the system would come to the application.

Since the monitor is not in control, information will be sent to the application under three circumstances.

- While **`GetKey`** is executing the TI-83 Plus is turned off.
- While **`GetKey`** link activity is detected.
- If a system error is generated and allowed to be displayed, the Quit option is chosen by the user.

In all three circumstances, the system monitor will jump to the application at the label `AppPutAway`, or whatever label is used in the `AppVectors` table.

Sample code to handle the apps termination is given. The turning off situation is handled differently than the other two.

### Put Away Code

This code should not be used when the application terminates on its own. An application should follow the Stand-alone example to exit without the monitor initiating the termination.

```asm
AppPutAway:
;
;
; Application gets itself ready for terminating by cleaning any system flags
; or saving any information it needs to.
;
    RES     plotLoc, (IY+plotFlags)     ; draw to display & buffer
    RES     textWrite, (IY+sGrFlags)    ; small font written to
                                        ; display
; This next call resets the monitor control vectors back to the App Loader
;
    B_CALL  ReloadAppEntryVecs          ; App Loader in control of
                                        ; monitor
;
    LD      (IY+textFlags),0            ; reset text flags
;
; This next call is done only if application used the Graph Backup Buffer
;
    B_CALL  SetTblGraphDraw
;
; Need to check if turning off or not, the following flag is set when
; turning off:
;
    BIT     MonAbandon,(IY+monFlags)    ; turning off ?
    JR      NZ, TurningOff              ; jump if yes
;
; if not turning off then force control back to the home screen
;
; note: this will terminate the link activity that caused the application
; to be terminated.
;
    LD      A, iall                     ; all interrupts on
    OUT     (intrptEnPort), A
    B_CALL  LCD_DRIVERON                ; turn on LCD
    SET     onRunning, (IY+onFlags)     ; on interrupt running
    EI                                  ; enable interrupts

    B_JUMP  JForceCmdNoChar             ; force to home screen
;
TurningOff:
    B_JUMP  Putaway                     ; force App loader to do its
                                        ; put away
```
