---
title: Accessing User Variables Stored in RAM
chapterNumber: 2
sourcePages: "33-39"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# Accessing User Variables Stored in RAM

There are two ways to access variables.

- Use system routines that return pointers to them.
- Use system routines that recall the contents of variables.

This section addresses using system routines that return pointers.

Every variable that exists in the user data area has an entry in the variable Symbol Table structure. To access the data for a particular variable, the Symbol Table is searched for the variable's entry.

Applications can use system routines to search the Symbol Table.

There are two main search routines that are used to find variables in the Symbol Table. The routine you use depends on the type of variable being looked up. Program and AppVar variables have separate search routines from all other data types.

## Accessing Variables that Are Not Programs or AppVars

All of these variables have a type designator (e.g., tVarLst) as the first token in their variable name. See the naming conventions section above.

The routine to search the Symbol Table for these variables is FindSym.

- Input: OP1 = name of variable to search for

The sign byte need not have the correct data type of the variable; the search is done on the name alone.

For example, if an application looks up variable A, the data type cannot be known before searching because A can be a real or a complex data type.

The same applies to lists, which can be either real or complex.

- Output: See Output from a variable search on the Symbol Table section below.

## Accessing Programs and AppVar Variables

This type of variable does not have as part of its name a token that signifies its data type.

The routine to search the Symbol Table for these variables is ChkFindSym.

- Input: OP1 = name of variable to search for

For this routine, the input name must have the data type in the sign byte set correctly.

If the search is for a program variable having the data type in OP1 set to ProgObj, the search also finds variables of the ProtProgObj data type.

For example, if an application wants to look up program ABC but does not know whether it is a normal program, ProgObj, or a protected program, ProtProgObj, using OP1 as indicated below finds program ABC if it exists and is set to either program data type.

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ProgObj | tA | tB | tC | 00 | ? | ? | ? | ? |

05h                     41h 42h 43h

- Output: Output from a variable search on the Symbol Table section below.

## Output from a Variable Search on the Symbol Table

The output is the same for both search routines above.

- Does the variable exist?

The carry flag is set if the variable is not found.

The carry flag is reset if the variable is found.

Example:

```asm
B_CALL  FindSym        ; look up variable in OP1
JR      C,NotFound     ; jump if it is not created
```

- What data type is the variable?

When searching for some variables, the type is not always known.
ACC (accumulator) = data type of the variable
OP1 object type is also set to the variable data type.

::: info Note
Only the lower five bits of both the ACC and OP1 are set. The remaining bits are random and must be masked off to get the correct data type when checking.
:::

Example: Search for list L1 to determine if it is a real or complex list.

```asm
;                           LD      HL,L1name          ; OP1 = list L1 name
                            B_CALL  Mov9ToOP1          ; look up list variable in OP1
;                                                      ; jump if it is not created
                            B_CALL  FindSym            ; remove none data type bits
.                           JR      C,NotFound         ; jump if the list was complex
.
.                           AND     1Fh
L1name:                     CP      CListObj
                            JR      Z,ComplexList

                            DB      ListObj, tVarLst, tL1, 0
```

- Is the variable's data in RAM or archived in Flash ROM?

This is important information since variables that are archived need to be unarchived for use by nearly all system routines and also for easier direct access by applications.

- B register = 0 if the variable resides in RAM.

DE register = address in RAM of the first byte of the variable data structure.

The address returned is valid as long as no memory is created or deleted by archiving, unarchiving, creating, or deleting variables. If any of these actions are taken, it is necessary to relook up the variable and get the new address of the data structure.

- B register does not = 0 if the variable resides in archive.

Note: An archived variable may need to be unarchived to be used in certain system routines.

Example: Look up program ABC. If it is archived, then unarchive it.

```asm
                        LD          HL,ProgABC         ; OP1 = program ABC name
                        B_CALL      Mov9ToOP1
;                                                      ; look up program
                        B_CALL      ChkFindSym         ; jump if it is not created
                        JR          C,NotFound
;                                                      ; ACC = archived/unarchived info
                        LD          A,B                ; is it archived?
                        OR          A                  ; jump if not
                        JR          Z,NotArchived
;                                                      ; unarchive the var
                        B_CALL      Arc_Unarc
NotArchived:

ProgABC:                DB      ProgObj, 'ABC', 0
```

Example: Search for list L1 and set DE = to the number of elements in the list.
Assume it is not archived.

```asm
;                       LD      HL,L1Name   ; OP1 = list L1 name
                            B_CALL  Mov9ToOP1
;                                           ; look up list variable in OP1
                            B_CALL  FindSym     ; jump if it is not created
    .                       JR      C,NotFound
    .                                           ; HL = pointer to data structure
    .                       EX      DE,HL       ; get the LSB of the number elements
    L1Name:                 LD      E,(HL)      ; move to MSB
                            INC     HL          ; DE = number elements in L1
                            LD      D,(HL)

                            DB      ListObj, tVarLst, tL1, 0
```

- A pointer to the variable's Symbol Table entry.
    The HL register = address of the variable's Symbol Table entry.

This is returned for both archived and unarchived variables. The Symbol Table entries for all variables reside in RAM.

## Creating Variables

There are two ways that variables can be created.

- Use system routines that create them directly.
- Use system routines that store a value to a variable, creating that variable if it does not already exist.

This section addresses the first method, and the following section deals with the second method.

- Variables can only be created in RAM. Once created, they can be archived to the Flash ROM.

- A variable that already exists, even if archived, should not be recreated without first deleting the current one. See Deleting Variables section below.

Routines that create variables do not check to see if a variable currently exists before creating it. An application must check by searching the Symbol Table for the variable. See routines FindSym and ChkFindSym. If this is not done, multiple versions of the same variable exist leading to unpredictable side effects.

- The graphing equations always exist, and therefore must be deleted before recreating them. Always create the equation immediately after deleting it to avoid system crashes.

- Do not create variables with sizes outside of their specified limits. For example, do not create a list with 1000 elements. The system does not check for these types of errors when creating a variable.

Some system routines will fail and may cause a lock-up condition if bad data is input to them.

For more information see the Variable Data Structure section earlier in this chapter.

- If there is not enough free memory available to create a variable, a system memory error is generated, and the system's error context will take over execution.

This can be avoided in two ways.

- Use the routine MemChk to see if there is enough free memory available before attempting to create the variable.
- Use an error exception handler to trap the memory error (if one is generated).

To use option one, the size of the Symbol Table entry and the data structure must be computed by the application. Therefore, the easiest is option two.

See the Error Handlers section.

- When a variable is created, its data structure is not initialized. Only the two-byte size field, if one is part of the structure, is initialized to the size the variable was created at. For example, after creating a complex variable, the entire 18 bytes of the data structure contain random values.

After creating a list with 23 elements, the first two bytes of the data structure are set to the number of elements, 17h 00h, the number of elements in hex, with the LSB followed by the MSB.

If created data structures are not initialized by applications before returning to normal system operation, the potential for a lock-up condition is very high.

- Routines for creating variables:

  ```
  Create0Equ    CreateEqu     CreatePair    CreateStrng
  CreateRList   CreateCList   CreateRMat
  CreateReal    CreateCplx    CreatePict
  CreateAppVar  CreateProg    CreateProtProg
  ```

- Inputs:
  - OP1 = variable name to create.
  - HL = Number of bytes, number of elements or a dimension for some.
  - See the System Routine Documentation for exact inputs for each routine.

- Outputs:
  - Possible memory error, see above.
  - OP4 = variable name created with its sign byte set to the correct data type
  - OP1 = random
  - DE = pointer to data structure
  - HL = pointer to Symbol Table entry

For example, create a real list CAT with one element and initialize that element to a value of five. Return CA = 0 if the variable is created, else CA = 1 if there is not enough memory.

```asm
Create_CAT:

                        LD         HL,CatName

                        B_CALL     Mov9ToOP1    ; OP1 = name

;

                        AppOnErr NoMem          ; install error handler

;

                        LD         HL,1         ; 1 element list

                        B_CALL     CreateRList  ; ret from call if no mem error

                        INC        DE

                        INC        DE           ; DE = pointer to start of element 1

                        LD         HL,FP_5

                        LD         BC,9

                        LDIR                    ; set first element = 5

;

                        AppOffErr               ; remove error handler

;

                        OR         A            ; CA = 0 if successful

                        RET

CatName:

                        DB         ListObj, tVarLst, 'CAT', 0

FP_5:

                        DB         00h,80h,50h,00h,00,00,00,00,00

;

; control comes here if memory error during create

;

NoMem:

                        SCF                     ; CA = 1 if not successful

                        RET
```

## Storing to Variables

There are system routines that can be used to store to the entire contents of a variable's data structure.

These routines store a real or complex variable to N, X, Y, R, T, θ.

StoN                    StoX          StoY

StoR                    StoT          StoTheta

StoAns stores any numeric, equation or string to Ans.

StoOther stores to any numeric, equation or string variable.

Attributes of these routines include:

- If the variable that is being stored to does not exist, it is created if enough free RAM is available.
- The current contents of the variable are not deleted if the new data being stored to the variable does not fit in memory.
- Error checking is done to make sure that the data type being stored to the variable is valid for that variable.
- If the variable being stored to is archived, a system error is generated.
- Since system errors can be generated by these routines, an error handler should be placed around calls to them. See the Error Handlers section.

The details on inputs and outputs for these routines can be found in the System Routine Documentation.

::: info Note
The following example uses the routine PushRealO1. See the Floating Point Stack section for details.
:::

Example: Store a value of 1.5 to variable Z

return CA = 0 if successful
CA = 1 if failed to store

```asm
Sto_Z:                      B_CALL     OP1Set1     ; OP1 = 1
;                           LD         A,15h       ; OP1 = 1.5
                            LD         (OP1+2),A   ; 1.5 -> FPST
;                                                  ; OP1 = 00000000000
;                           B_CALL     PushRealO1  ; OP1 = Z VAR NAME
;                           B_CALL     ZeroOP1     ; install error handler
Fail:                       LD         A,'Z'       ; attempt to store, RET if no error
                            LD         (OP1+1),A   ; remove error handler
                                                   ; CA = 0 for store is good
                            AppOnErr Fail
                                                   ; CA = 1 for no store
                            B_CALL     StoOther

                            AppOffErr

                            OR         A

                            RET

                            SCF
                            RET
```

## Recalling Variables

There are system routines that can be used to recall the contents of real and complex variables to `OP1`/`OP2`.

RclVarSym                        RclY      RclN    RclX  RclAns

Attributes of these routines include:

- If the variable does not exist or if it is archived, a system error is generated.
- If the variable is real, `OP1` = the value.
- If the variable is complex, `OP1` = real part; `OP2` = imaginary part.

Note: Since system errors can be generated by these routines, an error handler should be placed around calls to them.

The details on inputs and outputs for these routines can be found in the System Routine Documentation.

Example: Recall the contents of variable C, assume it is created and not archived, and check if it is real.

```asm
                        B_CALL  ZeroOP1    ; OP1 = 00000000000

                        LD      A,'C'

                        LD      (OP1+1),A  ; OP1 = C var name

;

                        B_CALL  RclVarSym  ; OP1/OP2 = value

                        B_CALL  CkOP1Real  ; ACC = type, Z = 1 if real
```

- Any variable that has an entry in the Symbol Table can be deleted, even if the data is archived.
- Preallocated system variables located in system RAM, such as `Xmin`, cannot be deleted.
- There are some system variables that also reside in user RAM. They are created in the same way as user variables and have Symbol Table entries. All of these system variables are spelled with an illegal first character so that they are excluded from any menus that show the current variables that exist.

Some of these variables include `#` and `!`, which are two program variables used for home screen entry and the first level of last entry. None of these variables should be deleted.

- The graph equations should not be deleted without immediately recreating them. The TI-83 Plus system will crash if these equations are not created.

If an application wants to free the RAM used by a graph equation, it can delete the equation and immediately recreate the equation with a size of 0 bytes. See the `Create0Equ` routine for further information.

- When a variable is deleted, its Symbol Table entry and its data structure are removed from RAM. If the data was archived, only the Symbol Table entry is removed from RAM and the archive space made available. Deleting an archived variable will not free much RAM space for other uses.

There are no holes left in RAM when a variable is deleted. Both the user memory and Symbol Table are immediately compressed, and all of the freed RAM now becomes part of the free RAM area.

- There are three routines for deleting variables -- `DelVar`, `DelVarArc`, and `DelVarNoArc`. The difference between them is how an archived variable is handled.

Common inputs:

HL = pointer to the variable's Symbol Table entry

DE = pointer to the variable's data structure

::: info Note
These inputs are output from a successful Symbol Table search, such as `FindSym`.
:::

| Routine | Behaviour |
| --- | --- |
| `DelVar` | Errors if the variable is archived. Checks `B` to be non-zero. If the contents is non-zero, it assumes the variable is archived and generates a system error. Otherwise, deletes it from RAM. The `B` register is set by any of the Symbol Table search routines to reflect whether or not a variable is archived. |
| `DelVarArc` | Deletes the variable if archived or unarchived. Checks `B` to be non-zero. If the content is non-zero, then it assumes the variable is archived and deletes it from the archive. Otherwise, deletes it from RAM. The `B` register is set by any of the Symbol Table search routines to reflect whether or not a variable is archived. |
| `DelVarNoArc` | Assumes the variable is not archived and deletes it from RAM. Does not check `B` and assumes the pointers input are RAM pointers, not pointers into the archive space. Only use this routine if you are absolutely sure that the variable resides in RAM. |

::: info Note
OP1 through OP6 are kept intact.
:::

For example, if matrix `[A]` exists and is not archived, delete it and recreate it with a dimension of five rows and three columns.

return CA = 0 if successful, or
CA = 1 if it was archived or there was not enough free RAM to create it.

```asm
Create_MatA:

                        LD         HL,MatAname

                        B_CALL     Mov9ToOP1    ; OP1 = name

                        B_CALL     FindSym      ; look up

                        JR         C,CreateIt   ; jump if it does not exist

;

                        LD         A,B

                        OR         A            ; archived?

                        JR         NZ,Failed    ; jump if it is archived

;

                        B_CALL     DelVarNoArc  ; delete it, it is not archived

CreateIt:

                        AppOnErr Failed         ; install error handler

;

                        LD         HL,5*256+3   ; dim wanted 5x3

                        B_CALL     CreateRMat   ; ret from call if no mem error

;

                        AppOffErr               ; remove error handler

;

                        OR         A            ; CA = 0 if successful

                        RET

MatAName:

                        DB         MatObj, tVarMat, tMatA, 0

;

; control comes here if memory error during create

;

Failed:

                        SCF                     ; CA = 1 if not successful

                        RET
```

## Archiving and Unarchiving

Applications can use the Flash archive area in the same way as users do during normal system operation. Variables can be archived - moved from RAM to the archive area. They can also be unarchived - removed from the archive area and placed into RAM.

More information on the uses of archiving can be found in the TI-83 Plus Graphing Calculator Guidebook.

Note: Most system routines are not designed to work with variables stored in the Archive area, and many do not check for this condition. Be sure to check where variables are located, RAM or Archive, before using them as inputs to system routines.

- What can be archived?

  All user variables can be archived, except the following (listed by type):

  - `RealObj` / `CplxObj`: `X`, `Y`, `T`
  - `ListObj` / `CListObj`: `RESID`, `IDList`
  - `EquObj`, `NewEquObj`: Any

- What cannot be unarchived?

  - `GroupObj`
  - `AppObj`

- Entry Point

`Arc_Unarc` archives or unarchives the variable named in `OP1`. If the variable in `OP1` is archived, it is unarchived; otherwise it is archived. See the System Routine Documentation for further information.

System errors can be generated. See the Error Handlers section for further information.

A battery check should be done before attempting to archive a variable. There is a risk of corrupting the archive if the attempt fails due to low batteries. Applications should display a message informing users to replace the batteries if low batteries are detected.

As an Archive example, archive the variable whose name is in `OP1`.

```asm
                            B_CALL     Chk_Batt_Low ; check battery level
                            RET        Z            ; ret if low batteries

;                           B_CALL     ChkFindSym   ; return if variable does not exist
                            RET        C            ; get archived status
;                           LD         A,B          ; if non zero then it is archived
;                           OR         A            ; already archived
errorHand:                                          ; ret if archived
                            RET        NZ           ; install error handler
                            AppOnErr   errorHand

                            B_CALL     Arc_Unarc    ; archives the variable

                            AppOffErr               ; remove error handler

                            RET
```

Related Routines

| Routine | Description |
| --- | --- |
| `ChkFindSym` | Searches the Symbol Table for a variable. |
| `MemChk` | Returns the amount of free RAM available. |

See the System Routine Documentation for further information.
