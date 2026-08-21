---
title: Archiving and Unarchiving
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "52-57"
printedPages: "42-47"
section: Archiving and Unarchiving
pageCoverage: "52 from heading Archiving and Unarchiving; 53-56 full; 57 until heading Manipulation Routines"
inTextPageRefs:
  - "See the Error Handlers section"
  - "See the Accessing User Variables Stored in RAM section"
  - "See Variable Data Structures section"
  - "See the System Routine Documentation for further information"
possibleTypos:
  - "The following can not be unarchived"
  - "Fig. 2.11 below shows the format (caption is Table 2.11)"
  - "fill the 16 byte cache with mode data"
  - "In Ram, the solution would be"
  - "BHL_plus_DE in comments vs BHL_Plus_DE as the label"
  - "Table 2.11 and Table 2.12 share the same caption"
---

# Archiving and Unarchiving

Applications can use the Flash archive area in the same way as users do during normal system operation. Variables can be archived - moved from RAM to the archive area. They can also be unarchived - removed from the archive area and placed into RAM. More information on the uses of archiving can be found in the TI-83 Plus Graphing Calculator Guidebook.

::: info Note:
Most system routines are not designed to work with variables stored in the Archive area, and many do not check for this condition. Be sure to check where variables are located, RAM or Archive, before using them as inputs to system routines.
:::

- **What can be archived?**

  All user variables can be archived, **except** the following (listed by type):

  |-|-|
  | `RealObj` / `CplxObj`: | `X`, `Y`, `T`, `θ` |
  | `ListObj` / `CListObj`: | `RESID`, `IDList` |
  | `EquObj`, `NewEquObj`: | Any |

- **What cannot be unarchived?**

  The following can not be unarchived:

  - `GroupObj`
  - `AppObj`

- **Entry Point**

  |-|-|
  | **`Arc_Unarc`** | If the variable in `OP1` is archived, unarchive it, otherwise archive it. See the System Routine Documentation for further information. |

  System errors can be generated. See the Error Handlers section for further information.

  A battery check should be done before attempting to archive a variable. There is a risk of corrupting the archive if the attempt fails due to low batteries. Applications should display a message informing users to replace the batteries if low batteries are detected.

  As an Archive example, archive the variable whose name is in `OP1`.

  ```asm
      B_CALL  Chk_Batt_Low    ; check battery level
      RET     Z               ; ret if low batteries
  ;
      B_CALL  ChkFindSym
      RET     C               ; return if variable does not exist
      LD      A,B             ; get archived status
      OR      A               ; if non zero then it is archived
                              ; already
      RET     NZ              ; ret if archived
      AppOnErr errorHand      ; install error handler
  ;
      B_CALL  Arc_Unarc       ; archives the variable
  ;
      AppOffErr               ; remove error handler
  errorHand:
      RET
  ```

### Related Routines

|-|-|
| `ChkFindSym` | Searches the Symbol Table for a variable. |
| `MemChk` | Returns the amount of free RAM available. |

See the System Routine Documentation for further information.

### Accessing Archived Variables without Unarchiving

Variable data residing in the archive can be accessed without unarchiving the data to RAM. This is a read-only operation, an application cannot write data directly to the archive.

- **Locating archived variables**

  Archived variables will have an entry in the Symbol Table that contains information on where the data resides in the archive.

  The Symbol Table search routines used to locate variables in RAM, `FindSym` and `ChkFindSym`, are also used to locate variables in the archive. See the Accessing User Variables Stored in RAM section for a detailed explanation of these routines.

  If a variable is archived, the output from the Symbol Table search routine will return two key pieces of information.

  |-|-|
  | `B` register | ROM page of the start of the archived data. |
  | `DE` register | the offset on the ROM page to the start of the archived data. |

- **How is variable data stored in the archive?**

  The actual data for a variable has the same structure as when it resides in RAM. See Variable Data Structures section for further information.

  In addition to the variable’s data structure, a copy of the variable’s Symbol Table entry is also stored in the archive. Fig. 2.11 below shows the format used for each variable stored in the archive.

  <table>
  <thead>
  <tr>
  <th>Data valid</th>
  <th colspan="2">Size of symbol entry + Data</th>
  <th>Size varies by the name size and data type</th>
  <th>Size computed the same as variables in RAM</th>
  </tr>
  </thead>
  <tbody>
  <tr>
  <td>Flag</td>
  <td>LSB</td>
  <td>MSB</td>
  <td>Symbol Table Entry</td>
  <td>Variable Data Structure</td>
  </tr>
  <tr>
  <td colspan="5">Increasing addresses --------&gt;</td>
  </tr>
  </tbody>
  <caption>Table 2.11: Format of Archive Stored Variables</caption>
  </table>

  Archived data for a single variable can cross ROM page boundaries. System routines to read from the archive are provided to make this cross boundary situation transparent to applications.

- **Reading bytes from the archive**

  There are two methods provided for reading data from the archive — direct and cached.

  - **Direct**

    This method involves an application reading either one or two bytes at a time from the archive — supplying both the ROM page and offset to the data to be read.

    |-|-|
    | Inputs: | `B` register = ROM page of byte(s) to copy <br> `HL` register = offset on the ROM page to the byte(s) to copy |

    Routines:

    |-|-|
    | **`LoadCIndPaged`** | Copies a byte from the archive to `C` |
    | | `C` = byte from archive <br> `B`, `HL` = intact |
    | **`LoadDEIndPaged`** | Copies two bytes from the archive to `DE` |
    | | `E` = first byte read <br> `D` = second byte read <br> `B`, `HL` = location of the second byte, crossing a ROM page boundary is handled |

    Recommended support routines that an application should include as part of the application.

    ```asm
    LoadCIndPaged_inc:
        B_CALL  LoadCIndPaged   ; read byte from archive
    ;
    ; fall thru and INC pointer past byte read
    ;
    inc_BHL:
        INC     HL              ; increment offset in page
        BIT     7,h             ; cross page boundary?
        RET     Z               ; no, B, HL = ROM page and
                                ; offset
    ;
        INC     B               ; increase ROM page number
        RES     7,H
        set     6,H             ; adjust offset to be in
                                ; 4000h to 7FFFh
        RET
    ;
    LoadDEIndPaged_inc:
        B_CALL  LoadDEIndPaged  ; read 2 bytes from
                                ; archive
        JR      inc_BHL         ; move pointer to byte
                                ; after 2 read
    ```

  - **Cached**

    This method provides management of the ROM page and offset of data in the archive while reading multiple bytes. These values are stored in predefined system RAM locations. A 16 byte RAM cache is used to queue up consecutive data from the archive. There are two routines used.

    |-|-|
    | **`SetupPagedPtr`** | Sets the initial value of the system RAM used to track the current read location and the current amount of data in the cache. This must be called before any data is actually read. |
    | Inputs: | `B` register = ROM page of first byte to copy. <br> `HL` register = offset on the ROM page to the first byte(s) to copy. |


    |-|-|
    | **`PagedGet`** | This routine has two functions. First is to fill the 16 byte cache with mode data from the archive, whenever it has been completely read. Second, is to return the next byte from the cache to the caller. The first byte returned is at the location input to `SetupPagedPtr`, followed by each consecutive byte that follows. |
    | Inputs: | Initial inputs are set by `SetupPagedPtr`, and are updated after each subsequent call to `PagedGet`. |
    | Outputs: | `ACC` = byte read. <br> Cache pointers updated. <br> Cache reloaded with next 16 bytes of archive if exhausted. |

    ::: info Note:
    Both of these methods, direct and cached, will force an application to read data from the archive sequentially. This can be very inefficient if the eightieth byte of an archived equation needed to be read. An application would have to read through the first 79 bytes one at a time.

    In Ram, the solution would be to add 80 to the address of the start of the equation and then do one read. In the archive, it is not as simple. An application has to be wary of ROM page boundaries and offsets into a ROM page.
    :::

    Applications can use the following code to add a two byte value to a ROM page and offset archive address, so that page boundary crossing is adjusted for. This routine will work for adding values up to `4000h` (16K) maximum.

    ```asm
    ;
    ; Add DE to ROM page and offset: B, HL
    ;
    BHL_Plus_DE:
        ADD     HL,DE           ; add DE to the offset HL
        BIT     7,H             ; cross page boundary?
        RET     Z               ; no, B, HL = ROM page and offset
    ;
        INC     B               ; increase ROM page number
        RES     7,H
        SET     6,H             ; adjust offset to be in 4000h
                                ; to 7FFFh
        RET
    ```

    For example, look up archived AppVar `MYAPPVAR`, and read past its Symbol Table entry in the archive to reach the data. Then read the two size bytes of the AppVar.

    <table>
    <thead>
    <tr>
    <th>Data valid</th>
    <th colspan="2">Size of Symbol entry + Data</th>
    <th>Size varies by the name size and data type</th>
    <th>Size computed the same as variables in RAM</th>
    </tr>
    </thead>
    <tbody>
    <tr>
    <td>Flag</td>
    <td>LSB</td>
    <td>MSB</td>
    <td>Symbol Table entry</td>
    <td>Variable Data Structure</td>
    </tr>
    <tr>
    <td colspan="5">Increasing addresses --------&gt;</td>
    </tr>
    </tbody>
    <caption>Table 2.12: Format of Archive Stored Variables</caption>
    </table>

    ```asm
        LD      HL,MyAppVar
        RST     rMov9ToOP1      ; OP1 = AppVar name
        B_CALL  ChkFindSym      ; find Symbol Table entry,
                                ; and get pointers
    ;
    ; B = ROM page and DE = offset, to start of data in the archive
    ;
        EX      DE,HL           ; B, HL now points to the
                                ; data of the variable
        CALL    LoadCIndPaged_inc   ; skip data valid flag
        CALL    LoadDEIndPaged_inc  ; skip data length, B, HL
                                ; at symbol entry
    ;
    ; now the size of the Symbol Table entry needs to be computed so that
    ; it can be skipped over to get to the AppVar’s data structure
    ;
        LD      DE,5            ; DE = offset to name
                                ; length of AppVar
        CALL    BHL_plus_DE     ; add DE to B, HL:
                                ; page, offset
    ;
        CALL    LoadCIndPaged_inc   ; C = name length, B, HL
                                ; advanced
        LD      E,C             ; DE = offset to start of
                                ; AppVars data
    ;
        CALL    BHL_plus_DE     ; add DE to B, HL: page,
                                ; offset
    ;
        CALL    LoadDEIndPaged_inc  ; DE = size bytes of
                                ; AppVar,
        RET

    MyAppVar:
        .asciz  AppVarObj, 'MYAPPVAR'

    BHL_Plus_DE:
        ADD     HL,DE           ; add DE to the offset HL
        BIT     7,H             ; cross page boundary?
        RET     Z               ; no, B, HL = ROM page and
                                ; offset
    ;
        INC     B               ; increase ROM page number
        RES     7,H
        SET     6,H             ; adjust offset to be in
                                ; 4000h to 7FFFh
        RET
    ```
