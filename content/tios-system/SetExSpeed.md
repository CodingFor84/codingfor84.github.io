# SetExSpeed

Set execution speed to fast or slow.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | A = 0 to set slow speed (6Mhz) <br> A = 1 to set 15Mhz <br> A = FF to set fastest future speed
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | Flag register modified

This B_CALL is not available on TI-83 Plus version 1.12 or earlier. The
calling routine must check the software version before performing this
B_CALL. This routine is not as intrusive as [`GetSysInfo`](GetSysInfo) if all you need to
know is if the calculator is an earlier edition of TI-83 Plus.
See [`GetBaseVer`](GetBaseVer), [`GetSysInfo`](GetSysInfo)
This routine can be called on a TI-83 Plus unit running software version 1.13
and higher, but will not effect the operating speed of that unit.
On the TI-83 Plus Silver Edition, the operating system will set the speed
back to fast once the application or assembly program returns, regardless of
any settings changed. An exception to this is that the error handler will
leave the speed setting intact in the event a GoTo is desired.
Some system routines such as the IO utilities may set slow speed for certain
operations. These routines will restore the current speed upon completion.
Other routines, such as JforceCmdNoChar force fast speed. Normally an
application will not execute these routines except on completion.

### Example

Set fast speed if running on 1.13 or higher.

```asm
B_CALL       GetBaseVer          ; OS version in A, B
CP           2                   ; check major version
JR           NC, Above112        ; if 2.x, then > 1.12
CP           1                   ; if 0.x, then < 1.12
JR           NZ, Below112        ; major version = 1
LD           A, B                ;
CP           13                  ; check minor version
JR           C, Below112         ; C if minor version < 13

Above112:
LD           A, 0FFh             ; set fastest speed possible
B_CALL       SetExSpeed
JR           Done
Below112:                                      ; earlier than 1.12
;
;
;
Done:
```
