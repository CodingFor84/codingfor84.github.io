---
source: sdk83pguide.pdf
pdfPages: "120-122"
printedPages: "110-112"
section: Temporary Variables
pageCoverage: "120-122 full. Section continues after the proving slice (What should applications do? on PDF 123)."
inTextPageRefs:
  - "see the CleanAll routine in the following section"
  - "The Managing Temporary Variables section provides additional details."
  - "this information is noted in the System Routine Documentation"
possibleTypos:
  - "a check if made for available RAM"
  - "when using temporary variable"
  - "used the in the same manner"
  - "store in to a user variable"
  - "deleting temporary variable —"
  - "the line was parser, DE"
  - "(pTempCnt ) extra space"
---

## Temporary Variables

The parser can return results that cannot be fully contained in the OP registers due to their size. In these cases, the parser needs to return the result stored in a temporary variable. Temporary variables can also be created by parsing and not be returned as results (see the **`CleanAll`** routine in the following section).

A temporary variable is like any other user variable that can be created. They reduce free memory available and have Symbol Table entries. Temporary variables exist for the following data types:

`ListObj`  `CListObj`  `MatObj`  `StrngObj`  `EquObj`

Temporary variables are assigned unique names at the time that they are created. The first character of a temporary variable name is the `$`, followed by a two-byte counter, Least Significant Byte (LSB), Most Significant Byte (MSB). The counter is used to create the unique names. For example, if the fifth temporary variable is a list, it would be:

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td>ListObj<br>01h</td>
<td>$<br>24h</td>
<td>04h</td>
<td>00h</td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
</tr>
</tbody>
</table>

**Table 2.24: Temporary Variables Example**

`(pTempCnt)` is a two-byte counter in RAM that the system uses to generate the next temporary variable. This allows for up to 64K unique temporary variables.

The `(pTempCnt)` counter is initialized to `0000h` and is incremented after each new temporary variable is created. This counter needs to be managed properly when using temporary variable. It needs to be completely or partially reset periodically in order to keep temporary variable usage available. The Managing Temporary Variables section provides additional details.

Fig. 2.15 illustrates the location in RAM the temporary information is stored.

![Fig. 2.15: TI-83 Plus System RAM](images/fig-2-15-ti-83-plus-system-ram.png)

**Fig. 2.15: TI-83 Plus System RAM**

### Using Temporary Variables

Temporary variables can be used the in the same manner as any user variable. They can be modified, resized, used to store in to a user variable, and input to system routines.

These variables are called temporary as they are not intended for long term use. Their main purpose is to provide a way to hold onto intermediate results dynamically as the results are needed. Temporary variables should be freed up as soon as they are no longer needed. Some system routines will automatically free up temporary variables if they are used as inputs (this information is noted in the System Routine Documentation).

### Managing Temporary Variables

The life span of a temporary variable is determined by the application. Once a temporary variable is no longer needed, it can be marked dirty by the application. Marking a temporary variable dirty identifies it for deletion. Deleting the temporary variable frees the RAM space it occupied.

This marking scheme is used to save time while parsing an equation. The parser/executor does not use time deleting temporary variable — it only marks the temporary variable for deletion after the variable is no longer needed.

Every time a temporary variable is needed, a check if made for available RAM. If there is not enough free RAM, the temporary variables that are marked dirty are deleted one at a time until enough RAM has been freed. If enough RAM were free at the start of parsing, then in most cases, none of these deletions would take place.

A temporary variable is marked dirty by setting bit seven of the temporary variable’s sign byte located in its Symbol Table entry. For example, if `OP1` equals the name of a temporary variable to mark dirty:

```asm
MarkTemp:
    B_CALL  ChkFindSym      ; look up temp
;
; HL = pointer to Symbol Table entry
;
    SET     7,(HL)          ; mark dirty
    RET
```

### Deleting Temps and Setting (pTempCnt)

There are five different ways that temporary variables are deleted.

- Quitting the application and returning to the home screen — This will delete all temporary variables and reset `(pTempCnt)` equal to `0000h`
- System error context is started — This will delete all temporary variables and reset `(pTempCnt)` equal to `0000h`
- System routine **`EnoughMem`** — This routine is used to check if a certain amount of RAM is free. If the requested amount is not free, this routine will delete dirty temporary variables until either no more dirty temps exist, or the requested amount of RAM is available due to temporary variable deletions. `(pTempCnt)` is not affected.
- System Routine **`FixTempCnt`** — This routine is used to delete all temporary variables with a name that contains a counter value equal to `DE`.

  The parser uses this routine in its handling of temporary variables when parsing a program or the home screen entry.

  Before each line of the program is parsed, the current value of `(pTempCnt)` is saved. This value is used to create the next temporary variable needed.

  After parsing each line of the program, the resulting value, if one, is stored into the **`Ans`** variable. Once the result is stored into **`Ans`**, there can be no other temporary variable that may have been created during the parsing of the line that are still needed.

  Calling **`FixTempCnt`** with `DE` equal to save `pTempCnt`, will delete all temporary variables created by the last line parsed. The value `(pTempCnt )` is reset back to the value saved before the line was parser, `DE`.
- System Routine **`CleanAll`** — This routine is used when the error context is started, or control is returned to the home screen. This will delete all temporary variables and reset `(pTempCnt)` equal to `0000h`.
