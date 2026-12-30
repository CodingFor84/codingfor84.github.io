# GetSysInfo

Return nine bytes of system information, including current speed.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | `HL` = RAM location to save system information.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | (`HL`)...(`HL`+8) contain system information.
Registers destroyed: | ALL

This `B_CALL` is not available on TI-83 Plus version 1.12 and earlier. The calling routine needs to check the software version before performing this `B_CALL`. See also: [GetBaseVer](GetBaseVer). This routine returns nine bytes of data representing various aspects of system operation:

| Byte | Description |
| --- | --- |
| 00 | Boot code revision # (Major) |
| 01 | Boot code revision # (Minor) |
| 02 | Hardware revision # (`00` = TI-83 Plus; `NZ` on TI-83+ SE, TI-84+, and TI-84+ SE) |
| 03 | Lsn = Current Speed |
| 03 | Bit 4 reset if TI-83 Plus; set if 15 MHz model (TI-83+ SE, TI-84+, or TI-84+ SE) |
| 04 | Device code default |
| 05 | Reserved |
| 06 | Reserved |
| 07 | Reserved |
| 08 | Reserved |

### Example

Determine if running fast or slow.

```asm
    B_CALL GetBaseVer  ; OS version in A, B
    CP 2               ; check major version
    JR NC, above112    ; if 2.x, then > 1.12
                       ; CP           1
    JR NZ, MustBeSlow  ; if 0.x, then < 1.12
    LD A, B            ; major version = 1
    CP 13              ; check minor version
    JR NC, above112    ; C if minor version < 13
MustBeSlow:
    XOR A              ; set Z to show slow
    JR Done
Above112:              ; later than 1.12
    LD HL, OP1
    B_CALL GetSysInfo
    LD A, OP1+3
    AND 0Fh
Done:
```
