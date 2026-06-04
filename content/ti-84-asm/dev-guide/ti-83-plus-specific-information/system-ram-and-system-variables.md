---
title: System RAM and System Variables
chapterNumber: 2
sourcePages: "13-22"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# System RAM and System Variables

## System Flags

This area of RAM is used for bit flags. The TI-83 Plus accesses these flags through the Z80's IY register. The IY register is set to the start of this flag area and does not change, resulting in easy bit manipulation.

```asm
SET trigDeg,(IY+trigFlags)  ; set to degree angle mode
```

trigFlags is the byte offset from the start of the flag area.

Some system flags that an application might use are listed in Table 2.1, along with information needed to support basic ASM programming on the TI-83 Plus.

The values for these symbols are located in the include file, TI83plus.inc.

### Practical Notes

- Many of these flags are mode indicators, not persistent storage.
- Application-defined flags should be treated as temporary.
- Some comments in the source describe interactions with graphing, cursor, or key handling that should be preserved in the final conversion.

## OP1 through OP6 RAM Registers

This area of RAM is used extensively by the TI-83 Plus system routines for such things as:

- Executing floating-point math
- Passing arguments to and from system routines
- Extracting elements out of lists or matrices
- Executing the parser
- Formatting numbers for display

There are six OP registers allocated -- OP1, OP2, OP3, OP4, OP5, and OP6. Each of these labels are equated in the include file, TI83plus.inc.

Each of these OP registers is 11 bytes in length; they are allocated in contiguous RAM.

| Register | Size | Use |
| --- | --- | --- |
| OP1 | 11 bytes | General working register and primary floating-point input/output |
| OP2 | 11 bytes | Secondary working register |
| OP3 | 11 bytes | Additional working register |
| OP4 | 11 bytes | Additional working register |
| OP5 | 11 bytes | Additional working register |
| OP6 | 11 bytes | Additional working register |

Below are the Utility routines that manipulate the OP registers. See the System Routine Documentation for details.

OP1ToOP2                    OP2ToOP1  OP3ToOP1  OP4ToOP1  OP5ToOP1  OP6ToOP1
OP1ToOP3                    OP2ToOP3  OP3ToOP2  OP4ToOP2  OP5ToOP2  OP6ToOP2
OP1ToOP4                    OP2ToOP4  OP3ToOP4  OP4ToOP3  OP5ToOP3  OP6ToOP5
OP1ToOP5                    OP2ToOP5  OP3ToOP5  OP4ToOP5  OP5ToOP4
OP1ToOP6                    OP2ToOP6            OP4ToOP6  OP5ToOP6

Table 2.3: Transfer one OP register to another (11 byte operation)

OP1ExOP2 OP1ExOP3 OP1ExOP4 OP1ExOP5 OP1ExOP6
OP2ExOP4 OP2ExOP5 OP2ExOP6 OP5ExOP6

Table 2.4: Exchange one OP register with another (11 byte operation)

OP1Set0                 OP1Set4   OP2Set3     OP2Set8           OP3Set2
OP1Set1                 OP2Set0   OP2Set4     OP2SetA           OP4Set0

OP1Set2                 OP2Set1   OP2Set5     OP3Set0           OP4Set1

OP1Set3                 OP2Set2   OP2Set60    OP3Set1           OP5Set0
SetXXOP1                SetXXOP2
                                  SetXXXXOP2

Table 2.5: Load a floating-point value into an OP register (9 byte operation)

`CkInt`                   `CkOdd`     `CkOP1FPO` `CkOP1Pos`             `CkOP1Real`

`CkOP2FPO`                `CkOP2Pos`  `CkOP2Real`   `ClrOP1S`           `ClrOP2S`
`InvOP1S`                 `InvOP2S`   `CpOP1OP2`    `ConvOP1`

Table 2.6: Miscellaneous floating-point utility routines in OP registers

ZeroOP1                 ZeroOP2   ZeroOP3     ZeroOP

Table 2.7: Set an OP register to all zeros (11 byte operation)

## Safe RAM Locations for Application Use

If the amount of RAM an application needs is not too great, use safe pieces of RAM that exist in the System RAM area. These are chunks of RAM that are not used by system routines except under rare circumstances. They are, therefore, available as scratch RAM for the application.

| Location | Size | Notes |
| --- | --- | --- |
| `saveSScreen` | 768 bytes | Safe unless APD may occur |
| `statVars` | 531 bytes | Used for statistical results |
| `appBackUpScreen` | 768 bytes | Intended for applications and ASM |
| `tempSwapArea` | 323 bytes | Used during Flash ROM loading |

## System Variables Area

This area of system RAM consists of pre-allocated variables needed by much of the TI-83 Plus built-in functionality. Because they are floating-point numbers these variables are all nine bytes. Because these variables are always needed, the system always keeps them around and never changes their addresses.

There are two classes of system variables -- those that you can store to and recall from, and those that are referred to as output only variables because the system routines can store to them.

### System Variables that are Both Input and Output

In general, these values should only be changed by system routines that applications can call. Modifying these variables directly, rather than modifying them through the appropriate system routine, could corrupt the state of the system. Most of these system variables have restrictions on what values are valid to store to them. Using the system routine to store to them guarantees that the proper checks are made on the values being stored to them.

### Storing and Recalling System Variable Values

Since system variables are located at a fixed location in RAM, an application can access the contents of a system variable directly. This method is safe only when recalling a single system variable.

There is also a system routine that copies the contents of a system variable to `OP1`; the value in the accumulator determines what system variable is recalled. See `SysTok` values in Table 2.8.

`RclSysTok` Copies the contents of a system variable to `OP1`.

`StoSysTok` Stores the contents of `OP1`, if valid, to a system variable.

Note: An application should not modify the contents of a system variable directly; it should always use this system routine.

The system variable stored to is determined by the value in the accumulator.

Example: If you want to store -3 in `Xmin`:

            B_CALL     OP1Set3       ; Reg OP1 = Floating point 3
            B_CALL     InvOP1S       ; Negate FP number in OP1, OP1 = -3
            LD         A,XMINt       ; ACC = Xmin variable token value
            B_CALL     StoSysTok     ; store OP1 to Xmin,

Example: If you want to recall the contents of `Xmin` to `OP1`:

            LD         A,XMINt
            B_CALL     RclSysTok     ; OP1 = contents of Xmin, -3

### System Variables that Are Output Only

These are the statistical output variables. They are stored to after executing either the 1-varstat, 2-varstat, or a regression command. The TI-83 Plus system considers these variables invalid if no statistical command was executed; therefore, values are not stored to them.

Recall these values using the following system routine.

`Rcl_StatVar`      Recalls a statistical result into `OP1`, if statistics are valid. The accumulator contains a token value of the statistical variable to recall.

The token values are contained in the include file, TI83plus.inc.
