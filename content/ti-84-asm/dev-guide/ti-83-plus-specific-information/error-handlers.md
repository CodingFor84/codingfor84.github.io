---
title: Error Handlers
chapterNumber: 2
sourcePages: "99-102"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# Error Handlers

## Error Handlers

The system provides mechanisms for applications to install custom error handlers so that system errors (ERR:DOMAIN, memory errors during create, etc.) can be caught and handled gracefully instead of dropping to the system error context.

![Fig. 2.14: Error Flow](../images/fig-2-14-error-flow.png)

## Nested Error Handlers

Support for nesting handlers (AppOnErr / AppOffErr pairs).

Common pattern (seen in variable create/store examples throughout this chapter):

```asm
AppOnErr ErrorHandler
; ... code that might generate system error (e.g. CreateRList, StoOther, Arc_Unarc)
AppOffErr
; normal path
RET

ErrorHandler:
SCF   ; indicate error to caller, or handle
RET
```

See the specific examples in the Accessing... and other sections for `AppOnErr` / `AppOffErr` usage with memory checks and variable operations.

Always pair them correctly to avoid stack corruption or leaked handlers.

For the full list of error types and when they are generated, see the Error Handlers section and the JError / JErrorNo routines.
