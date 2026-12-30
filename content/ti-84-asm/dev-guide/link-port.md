---
title: Link Port
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "103-109"
printedPages: "93-99"
section: Link Port
pageCoverage: "103 from heading Link Port; 104-108 full; 109 until heading Tools and Utilities Layer"
flags:
  - "PDF 103 starts at teal H3 Link Port (no APD leftover on this page; APD ended on 102)"
  - "PDF 109 leftover TOOLS AND UTILITIES LAYER / Error Handlers omitted"
  - "No How does… heading on this slice. Send and receive bytes is a Symbol-bullet list item (black body, not teal/underlined). Example one/two/three are Arial bold black body, not teal headings — shipped as bold run-ins, not H2"
  - "Example one XML left 189 (second-bullet child). Example two/three XML left 162 (body margin), so they end the list (same rule as Deleting Variables Create_MatA)"
  - "dump_table_grid found no boxed tables on 103-109; drawn rules on 105 are the Note box. AppGetCalc / Rec1stByte blocks shipped as headerless -|- hanging tables at the parent bullet text column"
  - "CBL/CBR trademark glyph is XML U+F8EA; shipped as ™ from the page picture. Page 104 example prose says CBL with no ™"
  - "ON key is font JHEECK+TT10F2o00 (É); shipped as kbd ON"
  - "Symbol bullets written as Markdown -. Nested en-dashes (Times, Bits 0 and 1 / Example one) written as nested -"
  - "Extra Distiller spaces after TI-83 Plus stripped. Distiller bold-space splits (is received, or computer without, An error handler should) joined as plain text"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
inTextPageRefs:
  - "See the System Routine Documentation for more details."
possibleTypos:
  - "Communications to and from the TI-83 Plus calculator is possible"
  - "applications that either interacts"
  - "the systems link protocol"
  - "The following systems routines"
  - "if the variable received does exist already"
  - "l1name vs label L1name:"
  - "read_Loop vs JR Read_Loop"
  - "JR Z,..noio vs NoIO:"
  - "JR NZ, noIO vs NoIO:"
  - "AppOnErr Linkfail vs label linkfail:"
  - "EndexIO vs JR endexio"
---

# Link Port

Communications to and from the TI-83 Plus calculator is possible through the 2.5 mm I/O port using the unit-to-unit cable or a TI-GRAPH LINK™ cable (still used on older TI-83 Plus units without USB; on TI-84+ models, PC transfers use a mini-USB cable with TI Connect CE).

::: info TI-84+ / TI-84+ SE note
Monochrome TI-84+ and TI-84+ SE calculators include a mini-USB OTG port in addition to the 2.5 mm I/O link port (`bport` / `D0`–`D1`) described here. The USB port uses separate hardware ports and OS routines, while the 2.5 mm I/O port remains compatible with TI-83 Plus link code.
:::

Applications can use the link port for transferring data on two different levels.

- Using system routines that send/receive TI-83 Plus variables using the systems link protocol. There are three system routines that are used:

  |-|-|
  | **`AppGetCalc`** | Retrieves a variable from a TI-83 Plus or TI-83 calculator. |
  | **`AppGetCbl`** | Retrieves a variable from a Calculator Based Laboratory™ (CBL™) or Calculator Based Ranger™ (CBR™) device. |
  | **`SendVarCmd`** | Sends a variable to a CBL™ or CBR™ device. |

  The **`AppGetCalc`** and **`AppGetCbl`** routines will automatically replace existing variable data if the variable received does exist already.

  No error handler is needed to be placed around calls to these routines. If any error occurs, a flag is returned to indicate that the link operation failed. Nothing more specific about the error is known.

  See the System Routine Documentation for more details.

  For example, assume that `L1` contains a list to set up the CBL to continuously poll for data using one of its probes, sends the list to the CBL, and polls it for data.

  ```asm
      CALL    l1name                  ; L1
      RES     onInterrupt,(IY+onFlags) ; clear break
      B_CALL  SendVarCmd              ; send L1 to start up
                                      ; CBL
      BIT     comFailed,(IY+getSendFlg) ; fail ?
      RET     NZ                      ; return if yes
  ;
  ; loop and read data into OP1
  ;
  read_Loop:
      CALL    GetNewValue             ; try to get another
                                      ; value
      RET     NZ                      ; ret if link failed
      CALL    StoreData               ; store data somewhere
      JR      Read_Loop
  ;
  ; get from CBL into var L1 and recall to OP1
  ;
  GetNewValue:
      CALL    l1name                  ; L1
      B_CALL  AppGetCbl               ; get data
      BIT     comFailed,(IY+getSendFlg) ; fail ?
      RET     NZ                      ; yes
  ;
  ; RCL L1(1) -> OP1
  ; ACC = size of list, 1 = CBL, 2 = CBR
  ;
  Rcl_new_val:
      CALL    l1name
      RST     rFindSym                ; look up L1 in symbol
                                      ; table
  ;
      INC     DE
      INC     DE                      ; move past size bytes
      EX      DE,HL                   ; HL = pointer to
                                      ; element 1
      RST     rMov9ToOP1              ; OP1 = val
      RET
  ;
  L1name:
      LD      HL,L1name
      RST     rMov9ToOP1              ; OP1 = L1 name
      RET
  ```

- Send and receive bytes of data directly through the port.

  This operation involves the application interpreting the data sent and received in a custom format. This type of communication is for applications that either interacts with another TI-83 Plus or computer without using the built-in messaging protocol, which is not documented in this developer’s guide.

  The TI-83 Plus link port uses two data lines, `D0` and `D1`, for communicating. These data lines are accessed through the `B-port` of the Z80.

  - Bits 0 and 1 are for writing/reading data, `D0` = bit 0, `D1` = bit 1.

  For example, the following code shows all of the values that can be written to the `B-port`.

  ```asm
      LD      A,D0LD1L
      OUT     (bport),A    ; is used for setting d0 low, d1 low

      LD      A,D0LD1H
      OUT     (bport),A    ; is used for setting d0 low, d1 high

      LD      A,D0HD1L
      OUT     (bport),A    ; is used for setting d0 high, d1 low

      LD      A,D0HD1H
      OUT     (bport),A    ; is used for setting d0 high, d1 high
  ```

  ::: info Note:
  Data lines are high when not in use.
  :::

  For example, the code below will poll the `B-port` until it detects some activity and then examine which line has the activity.

  ```asm
      IN      A,(bport)         ; poll the b-port
      CP      D0D1_bits         ; any data line go low ?
      JR      Z,no_activity     ; jump if no activity detected
  ;
      CP      D0HD1L            ; is d0 high ?
      JR      Z,d0_low          ; yes,
  ;
  ; else d1 is high
  ;
  ```

  The following systems routines are used for polling the link and sending/receiving a byte of data.

  |-|-|
  | **`Rec1stByte`** | Polls the link port for activity until either a byte is received, the <kbd>ON</kbd> key is pressed, or an error occurs during communications. <br> The cursor will be turned on by this routine. |
  | **`Rec1stByteNC`** | Polls the link port for activity until either a byte is received, the <kbd>ON</kbd> key is pressed, or an error occurs during communications. <br> The cursor is not activated by this routine. |
  | **`RecAByteIO`** | Attempts to read a byte of data. If no activity is detected in about 1.1 seconds, an error occurs. |
  | **`SendAByte`** | Attempts to send a byte of data. If no activity is detected in about 1.1 seconds, an error occurs. |

  An error handler should be set when using these routines. Each of these routines will generate system errors.

  See the System Routine Documentation for more details.

**Example one:**

The following routine is called to do a spot check of the link port for activity for a single byte of data being sent.

- If no activity is detected or any error occurs during communication, then `Z` = 0 is returned.
- If activity is detected, then the signal is debounced to make sure it is not random noise.
- The byte is then read and returned in the `ACC` with `Z` = 1.

```asm
haveIOcmd:
    IN      A,(bport)                     ; poll the port
    AND     D0D1_bits
    CP      D0D1_bits
    JR      Z,..noio                      ; jump if no activity
;
    DI                                    ; for speed
    LD      HL,ioData
    LD      (HL),A                        ; save code
    LD      BC,15                         ; debounce counter
dblp1:
    IN      A,(bport)                     ; poll again
    AND     D0D1_bits
    CP      (HL)                          ; still the same data?
    JR      NZ, noIO                      ; no, failed debounce
;
    DEC     BC                            ; dec counter
    LD      A, C
    OR      B
    JR      NZ, dblp1                     ; jump if debounce not done
;
    AppOnErr Linkfail                     ; set error handler
    SET     indicOnly,(IY+indicFlags)     ; no key scan
    B_CALL  RecAByteIO
EndexIO:
    RES     indicOnly,(IY+indicFlags)     ; read the byte
    LD      (ioData),A                    ; save data
;
    AppOffErr                             ; remove error handler
    LD      A,D0HD1H
    OUT     (bport),A                     ; reset B-port
    LD      A,(ioData)                    ; get data byte
    CP      A                             ; Z = 1 for successful
    EI
    RET
linkfail:
    LD      A,D0HD1H
    OUT     (bport),A                     ; reset B-port
NoIO:
    OR      1                             ; Z = 0 for fail
    EI
    RET
```

**Example two:**

In the following example, the routine in the above example is used to create a loop that checks for key input and also for a one byte command to be sent over the link port.

```asm
IO_Key_Lp:
    RES     indicOnly,(IY+indicFlags)     ; key scan turned on
    EI
    HALT                                  ; low power sleep mode
;
    B_CALL  GetCSC                        ; check for Scan Code on
                                          ; wake up
;
    CP      SkEnter                       ; jump if enter key
    JR      Z,HaveEnterKey
;
    CALL    haveIOcmd                     ; check for link
    JR      NZ,keylp1st                   ; jump if no byte sent
;
    JP      LinkCmdSent                   ; link command received
;
```

**Example three:**

This sample routine will attempt to send the register pair `HL` over the link port. RET `Z` = 1 if successful, else `Z` = 0.

```asm
sendHl:
    LD      A,H                           ; send H first
    PUSH    HL                            ; save L
    CALL    sendbyte                      ; send to other side
    POP     HL
    RET     NZ                            ; return if failed
    LD      A,L                           ; time to send L
;
sendbyte:
    DI
    PUSH    AF
    LD      A,D0HD1H                      ; set both data lines to high,
                                          ; free
    OUT     (bport),A
    POP     AF
    SET     indicOnly,(IY+indicFlags)
;
    AppOnErr linkfail                     ; See Example 1
    B_CALL  SendAByte                     ; system routine to send byte
    JR      endexio                       ; See Example 1
```
