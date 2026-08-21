---
title: Temporary Variables
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "120-123"
printedPages: "110-113"
section: Temporary Variables
pageCoverage: "120-123 full; Working with TI Language Localization Applications starts on 124"
flags:
  - "PDF 123 has no next-section heading (confirmed on the page picture). Localization opens on PDF 124. Whole page is this section."
  - "What should applications do? is black 17-pt bold (same face as inline CleanAll), not a blue H5; shipped as a bold line, not a heading"
  - "dump_table_grid on 120 jammed OP1 through +7 into one header cell; Table 2.24 rebuilt from the page picture + XML (2 rows, 9 columns). ListObj/01h and $/24h are stacked; 04h and 00h sit on the hex row (XML top 512), so a leading br keeps them with 01h/24h"
  - "dump_table_grid found no boxed tables on 121-123; drawn rules on 121 are Fig. 2.15"
  - "Fig. 2.15 cropped SVG --bbox 101,98,444,307 (settings + --suggest 101,98,443,307). Caption is in the crop; not restated as a markdown line. pdfimages -list empty on 120-123"
  - "ListObj CListObj MatObj StrngObj EquObj shipped as a 5-column headerless Markdown grid from the page picture"
  - "Symbol bullets written as Markdown -"
  - "Extra Distiller spaces after TI-83 Plus stripped (headers/footers only)"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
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
  - "It is also good a good practice"
  - "DE equal to save pTempCnt"
---

# Temporary Variables

The parser can return results that cannot be fully contained in the OP registers due to their size. In these cases, the parser needs to return the result stored in a temporary variable. Temporary variables can also be created by parsing and not be returned as results (see the **`CleanAll`** routine in the following section).

A temporary variable is like any other user variable that can be created. They reduce free memory available and have Symbol Table entries. Temporary variables exist for the following data types:

|-|-|-|-|-|
| `ListObj` | `CListObj` | `MatObj` | `StrngObj` | `EquObj` |

Temporary variables are assigned unique names at the time that they are created. The first character of a temporary variable name is the `$`, followed by a two-byte counter, Least Significant Byte (LSB), Most Significant Byte (MSB). The counter is used to create the unique names. For example, if the fifth temporary variable is a list, it would be:

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ListObj`<br>`01h` | `$`<br>`24h` | <br>`04h` | <br>`00h` | ? | ? | ? | ? | ? |

**Table 2.24: Temporary Variables Example**

`(pTempCnt)` is a two-byte counter in RAM that the system uses to generate the next temporary variable. This allows for up to 64K unique temporary variables.

The `(pTempCnt)` counter is initialized to `0000h` and is incremented after each new temporary variable is created. This counter needs to be managed properly when using temporary variable. It needs to be completely or partially reset periodically in order to keep temporary variable usage available. The Managing Temporary Variables section provides additional details.

![Fig. 2.15: TI-83 Plus System RAM](images/fig-2-15-ti-83-plus-system-ram.svg)

## Using Temporary Variables

Temporary variables can be used the in the same manner as any user variable. They can be modified, resized, used to store in to a user variable, and input to system routines.

These variables are called temporary as they are not intended for long term use. Their main purpose is to provide a way to hold onto intermediate results dynamically as the results are needed. Temporary variables should be freed up as soon as they are no longer needed. Some system routines will automatically free up temporary variables if they are used as inputs (this information is noted in the System Routine Documentation).

## Managing Temporary Variables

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

## Deleting Temps and Setting (pTempCnt)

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

**What should applications do?**

Most applications should be able to use the **`CleanAll`** routine to manage temporary variables. Applications should make a call to the **`CleanAll`** routine as soon as all temporary variables in use are no longer needed. This is especially important if temporary variables are going to be created in a looping environment. If the temporary variables are not cleaned before the loop is restarted, RAM will become full.

If some temporary variables are needed to be kept alive for extended periods of time, make sure that any other temporary variables that may be created by the application, or returned from the parser, are at least marked dirty when they are no longer needed. That way, the RAM they take up can be reused if needed.

It is also good a good practice to try and use the **`Ans`** variable instead of temporary variable. The **`StoAns`** routine can be used to store to the **`Ans`** variable.
