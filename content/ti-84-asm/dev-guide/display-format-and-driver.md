---
title: Formatting Numeric Values for Display
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "85-89"
printedPages: "75-79"
section: Formatting Numeric Values for Display
pageCoverage: "85 from heading Formatting Numeric Values for Display; 86-88 full; 89 until heading Reading the Display Driver After Setting X or Y Coordinates"
flags:
  - "PDF 85 leftover Displaying Text (three See the … lines) omitted"
  - "PDF 89 leftover from heading Reading the Display Driver After Setting X or Y Coordinates omitted (dummy-read listing and Writing to the display driver RAM)"
  - "dump_table_grid found no boxed tables on 85, 87-89; on 86 it reported Fig. 2.11 as a 4-column grid with empty cells and a Direction rowspan. Rebuilt from the page picture as cropped SVG, not an HTML table"
  - "Fig. 2.11 crop --bbox 114,483,274,100 (letter media box); --suggest included the paragraph above the figure and the sentence below the caption"
  - "Entry Points / FormReal list and LCD Command 05h–06h list shipped as headerless -|- tables; lcdinstport / lcddataport and (fmtDigits) too"
  - "fmtExponent / fmtEng and fmtRect / fmtPolar shipped as two hanging tables (blank line between the pairs in the PDF)"
  - "Nested Row (X) / Column (Y) bullets are font JHDOBK+TT10D9o00 with empty XML text; written as Markdown - (do not guess the glyph)"
  - "Symbol-font bullets written as Markdown -"
  - "Extra Distiller spaces after TI-83 Plus stripped"
  - "FormDCplx re^θi uses Symbol-font theta (XML θθθθ overlay); shipped as one θ"
inTextPageRefs:
  - "See the System Routine Documentation for further information."
possibleTypos:
  - "into a displayable string and specify the"
  - "The value will be Rounded based"
  - "Communication is done with the drive through"
  - "left most pixel"
---

# Formatting Numeric Values for Display

The following routines are used to convert `RealObj` (single floating-point) and `CplxObj` (pair of floating-points) values into displayable strings. These routines do not display the string.

### Entry Points

|-|-|
| **`FormReal`** | Converts a `RealObj` in `OP1` into a displayable string and specify the maximum width allowed for the string. If the current mode setting is SCI or ENG, the output string will reflect the setting. The value will be Rounded based on the maximum width entered and the current FIX setting. |
| **`FormBase`** | Converts a `RealObj` in `OP1` into a displayable string. Uses the current mode settings SCI, ENG, NORMAL, and FIX settings to format the string. The output can also be formatted as a fraction, or a degrees-minutes-seconds (DMS) number. If a value cannot be represented in the desired format, it defaults back to decimal. |
| **`FormEReal`** | Converts a `RealObj` in `OP1` into a displayable string and specify the maximum width allowed for the string. All mode settings are ignored. |
| **`FormDCplx`** | Converts a `CplxObj` value in `OP1`/`OP2` into a displayable string. Uses the current mode settings SCI, ENG, NORMAL, FIX setting, and complex output settings **a + bi** and **re^θi** to format the string. The output can also be formatted as a fraction or a degrees-minutes-seconds (DMS) number. If a value cannot be represented in the desired format, it defaults back to decimal. |

See the System Routine Documentation for further information.

## Modifying Display Format Settings

Resetting the next two flags signifies NORMAL mode setting.

|-|-|
| `fmtExponent`, (`fmtFlags`) = 1 | for scientific display mode |
| `fmtEng`, (`IY` + `fmtFlags`) = 1 | for engineering display mode |


|-|-|
| `fmtRect`, (`IY` + `numMode`) = 1 | rectangular complex display mode |
| `fmtPolar`, (`IY` + `numMode`) = 1 | polar complex display mode |

Fix setting:

|-|-|
| (`fmtDigits`) | = `0FFh` for FLOAT, no fix setting <br> = 0 – 9 if a fix setting is specified |

## Writing Directly to the Display Driver

The display driver is a device that controls the display. The driver contains RAM that represents what is currently being displayed. Commands are sent to the driver to modify, or access what is displayed. The following is a brief description of the commands that control the driver which is the Toshiba T6A04.

- Driver RAM
  The RAM on the driver is mapped to a grid of 64 rows of 12 bytes. Each row represents a row of pixels in the display with each byte representing eight pixels.

  The addressing of the RAM is done by setting a row and column value to address a particular byte. The addressing is built into the command used to set either a row or column value. The figure below shows the command values used to set either a row (X) or column (Y) value.

  ![Fig. 2.11: Command Values](images/fig-2-11-command-values.svg)

  The first byte — row `80h` and column `20h` — represents the eight pixels in the first row of the display’s left edge. The most significant bit of the byte is the left most pixel.
- Sending Commands
  The following areas must be considered when sending commands.
  - Interrupts should be disabled to send commands/data to the driver.
  - The LCD has a delay requirement of approximately 10us between operations. The following routine should provide adequate delay on the TI-83 Plus (not Silver Edition).

    ```asm
    lcd_busy:
        PUSH    AF
        INC     HL
        DEC     HL
        POP     AF
        RET
    ```
  - If the application is run on the Silver Edition at fast speed, the above routine will not provide a long enough delay. There are three options for solving this problem.
    - Triple or quadruple the delay time of the in-line code. This will solve the problem, but it may reoccur if another faster version is produced.
    - Do `B_CALL LCD_BUSY`. This is guaranteed to work, but may slow down a display intensive application.
    - Use a `CALL LCD_BUSY_QUICK`, where `LCD_BUSY_QUICK` is equated to `000Bh`. This is a new entry point that does not require the system overhead of a `B_CALL`. This call also works on earlier TI-83 Plus versions, but runs slightly faster than the required 10us and modifies the z/nz status flag. To use this on all versions, wrap it in another routine that saves and restores the flag register.

      ```asm
      lcd_busy_2:
          PUSH    AF
          CALL    LCD_BUSY_QUICK     ; = 000Bh
          POP     AF
          RET
      ```

      This will ensure that the routine runs on both the TI-83 Plus and Silver Edition with minimal additional time delays.

      ::: info TI-84+ / TI-84+ SE note
      Both the monochrome TI-84+ and TI-84+ SE run at 15 MHz in fast mode (`port $20` / `B_CALL SetExSpeed`), just like the TI-83 Plus Silver Edition. Use `LCD_BUSY_QUICK` (`000Bh`) or `B_CALL LCD_BUSY` on all TI-84+ models so LCD writes meet the ~10 µs delay at 15 MHz.
      :::
  - Communication is done with the drive through two IO ports:

    |-|-|
    | `lcdinstport` | = `10h` command port |
    | `lcddataport` | = `11h` data port |
  - Addressing a byte of RAM
    - **Row (X) addressing**

      **Commands `80h` to `BFh` —** sets the row address to 0 – 63 or top to bottom rows.

      Top Row

      ```asm
          LD      A,80h                 ; top row
          CALL    lcd_busy_2
          OUT     (lcdinstport),A
      ```

      Bottom Row

      ```asm
          LD      A,0BFh                ; last row
          CALL    lcd_busy_2
          OUT     (lcdinstport),A
      ```
    - **Column (Y) addressing**

      **Commands `20h` to `2Bh` —** sets the column address to 0 – `0Ch`.

      First byte of row

      ```asm
          LD      A,20h                 ; first byte of row
          CALL    lcd_busy_2
          OUT     (lcdinstport),A
      ```

      Last byte of row

      ```asm
          LD      A,2Bh                 ; last byte of row
          CALL    lcd_busy_2
          OUT     (lcdinstport),A
      ```
  - Setting auto addressing modes. The driver can act in four different ways after a read or write.

    |-|-|
    | **Command `05h`** | X Direction auto increment |
    | **Command `07h`** | Y Direction auto increment |
    | **Command `04h`** | X Direction auto decrement |
    | **Command `06h`** | Y Direction auto decrement |

    The TI-83 Plus system expects the driver to be in X-increment mode and must be set to this mode before giving control to the system.
- Reading the Contents of the Display Driver RAM

  ```asm
      CALL    lcd_busy_2
      IN      A,(lcddataport)   ; read disp byte that X and Y
                                ; settings point to
  ```
