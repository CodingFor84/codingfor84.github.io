---
title: Indicators, APD, and Link
chapterNumber: 2
sourcePages: "91-99"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# Run (Busy) Indicator, APD, and Link Port

## Run (Busy) Indicator

Control the "running" indicator in the upper right (see `indicFlags`, `indicRun`, `indicOnly`).

Useful during long computations or I/O.

## APD (Automatic Power Down)

APD timeout and handling. Applications should be aware that APD can occur and save/restore state if using `saveSScreen` etc. (see safe RAM notes).

## Link Port

Serial link I/O routines for communication with other calculators or computers.

Routines for sending/receiving bytes, packets, etc.

See the Link Port section and related routines in the System Routine Documentation. Applications doing link I/O should disable APD or handle it carefully (see `indicOnly` etc.).

For full protocol and error handling, refer to the original guide and example code in the simulator tools (Ch 4).
