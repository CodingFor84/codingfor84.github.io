---
title: Keyboard
chapterNumber: 2
sourcePages: "64-71"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# Keyboard

The keyboard is part of the Drivers layer. Applications typically use higher-level routines like `GetKey` and `GetCSC` for input, but direct access and scan code information is available for specialized needs.

(See Fig. 2.8: Calculator Scan Code for the key matrix/layout.)

Key routines include:

- `GetKey` — Waits for and returns a key press (with alpha/2nd handling etc.).
- `GetCSC` — Returns the current key scan code without waiting (for polling).
- Support for key press recording/playback in the simulator/debugger context (see Ch4).

For full scan code mapping and any mode flags (shift, alpha, etc.), see the keyboard driver details and `TI83plus.inc` equates.

Applications should usually rely on the system input routines rather than polling the hardware directly to respect APD, link activity, etc.
