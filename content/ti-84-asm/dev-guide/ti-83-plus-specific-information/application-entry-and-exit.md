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

See the flow diagrams (examples extracted via the pdf-render + pdf-crop-diagram scripts; repeat for the others on nearby pages):

- Fig. 2.16: Control Flow
- ![Fig. 2.17: Event Sequence](../images/fig-2-17-event-sequence.png)
- Fig. 2.18: Application Loader Process

(Full set of flow images should be added by running the render/crop scripts on pages ~115-120 for the three figures.)


## Stand-alone

### Start-up Code

### Exit Code

## Stand-alone with Put Away Notification

For apps that need notification when the user "puts them away" (switches away).

### Start-up Code

### Put Away Code

See the code skeletons and requirements in the source for header setup, branch tables (for multi-page apps), and proper use of `PutAway` vectors or equivalent.

This section is critical for Flash apps. Incorrect entry/exit is a common source of crashes or memory leaks after the app returns control to the OS.
