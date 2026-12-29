# PDF-specific settings — z80_cpu_user_manual

Document map for `z80_cpu_user_manual.pdf`. Written in the map pass (Ticket 34 pilot). Read this before every section.

## Paths

- **pdf:** `content/public/pdf/z80_cpu_user_manual.pdf`
- **output (waiting room):** `source-material/verbatim-extracts/z80_cpu_user_manual/`
- **images (waiting room):** `source-material/verbatim-extracts/z80_cpu_user_manual/images/`

## Document

- **pages:** 332
- **tagged:** yes
- **scope:** PDF 15–330 (printed 1–316). Skip cover/legal/revision history/TOC/lists of figures and tables (PDF 1–14) and Customer Support (PDF 331–332).
- **default-code-language:** `asm`
- **title:** Z80 CPU User Manual (Zilog UM008011-0816, Aug 2016)

`pdfinfo`: PDF 1.5, FrameMaker 8.0, Acrobat Distiller 9.0.0 (Windows), unencrypted, page size 612 × 792 pts (letter), tagged (`yes`).

## Page map

Verified across spot-checks on PDF 15, 18, 19, 21, 22, 50, 100, 200, 300, 329, 330, 331, 332.

| Region | PDF page numbers | PDF printed page numbers |
| --- | --- | --- |
| Cover | 1 | none |
| Legal / Disclaimer | 2 | `ii` |
| Revision History | 3–4 | `iii`–`iv` |
| Table of Contents | 5–10 | `v`–`x` |
| List of Figures | 11–12 | `xi`–`xii` |
| List of Tables | 13–14 | `xiii`–`xiv` |
| Body (`scope`) | 15–330 | 1–316. **Printed *N* = PDF *N* − 14** |
| Customer Support | 331–332 | 317–318 (**out of scope**) |

Always extract the PDF page to confirm. In-text “See page …” references use printed numbers; leave them as-is on the first pass and flag them.

## Headers and footers

Strip these on body pages:

- Top: `Z80 CPU` / `User Manual`, embedded Zilog logo JPEG (object 1025), and printed page number (left/right alternates even/odd pages).
- Bottom: `UM008011-0816` and section footer label (alternates left/right).

## Known oddities

- **Tagged PDF with FrameMaker warnings:** `pdfinfo -struct` and `pdfinfo -struct-text` emit harmless `Syntax Warning: Attribute SpaceAfter/SpaceBefore value is of wrong type (integer)` and `O object is invalid value (Link)` warnings, but still output usable reading order.
- **Zilog header logo JPEG (object 1025):** Every body page contains one embedded raster image (`110 × 73` JPEG, object ID `1025`). This is the header logo and must NOT be extracted as a figure.
- **Vector figures:** Diagrams (Figures 1, 2, 3, and likely most diagrams in the manual) are vector drawings absent from `pdfimages -list`. Crop with `crop_figure.py --bbox` (diagram-only, white background) and place the caption as Markdown directly underneath (`Figure N. Title {.caption}`). `crop_figure.py --suggest` supports period-delimited `Figure N.` captions — always verify suggested boxes against `pdftoppm` page renders before shipping.
- **Active-low overbar signal notation (ACCEPTED CONVENTION):** The PDF draws overbars directly over active-low signal names (e.g., MREQ, IORQ, RD, WR, M1, RFSH, HALT, WAIT, INT, NMI, RESET, BUSREQ, BUSACK), which `pdftotext` strips completely. You MUST inspect the rendered page PNGs (`pdftoppm`) to catch every overbar.
  - **Accepted convention (CEO 2026-12-29):** Bracketed spans `[SIGNAL]{.overline}` (e.g., `[MREQ]{.overline}`, `B/[W]{.overline}`) rendered via `markdown-it-bracketed-spans` + `.overline { text-decoration: overline; }` in VitePress `content/.vitepress/theme/custom.scss`. Concise, readable in raw Markdown, grep-friendly for signal names, and handles partial overbars cleanly.
- **FrameMaker footer label drift:** Even-page footers sometimes display the parent chapter name instead of the active subsection (e.g., PDF 20 footer says `Architectural Overview` during `Pin Functions`; PDF 22 footer says `Architectural Overview` during `Timing`).
- **Section boundary (`Pin Description` on PDF 18, accepted 2026-12-29):** PDF 18 (printed 4) ends with the `Pin Description` major heading and lead-in sentence referencing Figure 3; this belongs at the top of `pin-functions.md` (with `### Pin Functions` nested beneath it), splitting PDF 18 cleanly (`until Pin Description` / `from Pin Description`). Always check the PDF TOC and major heading hierarchy before splitting sections.
- **Instruction Set layout (accepted CEO 2026-12-29, PDF 85–329):** Split the 139 individual instruction entries into **one Markdown file per instruction** under `instructions/` (e.g., `instructions/ld-r-r.md`, `instructions/ld-a-i.md`) plus a grouped index page summarizing all variants by Z80 instruction group. Convert the 8-bit opcode bit-pattern boxes on each instruction card into **compact Markdown tables** rather than SVGs (grep-friendly, clean in light/dark mode).
- **Source PDF typos / diagram inconsistencies noticed in pilot (preserved verbatim, not silently fixed):**
  - PDF 15, Figure 1: Left control box contains stray vertical `I` / `n` characters in the original PDF vector graphic.
  - PDF 16, Figure 2: Alternate Register Set lists `B'` in both columns of row 2 (`B C | B' B'`) where `C'` belongs.
  - PDF 18, General Purpose Registers: `programing` (missing second `m`).
  - PDF 18, Instruction Register and CPU Control: `The control sections performs this function` (subject-verb mismatch).
  - PDF 19, Figure 3 vs. PDF 20 prose: Figure 3 labels pin 25 as `BUSRQ` (with overbar) and pin 6 as `CLK` (with overbar); prose heading on PDF 20 uses `BUSREQ` and prose heading on PDF 21 uses `CLK` without an overbar.
  - PDF 20, `BUSREQ` paragraph: The first prose occurrence (`BUSREQ forces...`) lacks an overbar, while the next two occurrences (`BUSREQ is normally...`, `Extended BUSREQ periods...`) have overbars.
  - PDF 21, `Timing`: `WAIT` lacks overbars in prose (`the WAIT signal`, `the WAIT line`), while PDF 23–24 show `WAIT` overlined.
  - PDF 23, `Memory Read Or Write`: `for almost any type of semiconductor memory type is met` (repeated `type` and subject-verb mismatch).
  - PDF 23–31, Figures 5–12, 14–15: `CLK` is drawn with an overbar inside the diagrams; Figures 4 and 13 draw `CLK` without an overbar.
  - PDF 24, Figure 6: Omits the `T1` label above the first clock cycle of the Memory Read Cycle.
  - PDF 26, Figure 8: Prints `WR. IORQ,` with a period instead of a comma after `WR`.
  - PDF 28, `HALT Exit`: `an NOP instruction` (indefinite article `an` before `NOP`).
  - PDF 29, Figure 11: Bottom signal line is labeled `RD or NMI` with overbars (`RD` appears to be a typo for `INT`).
  - PDF 30, `Power-Down Release Cycle`: `either NMI or ANT) or a RESET signal` (`ANT` without overbar instead of overlined `INT`).
  - PDF 31, Figure 15: Labels the two wait states `TWA` while prose and Figure 9 use `TW`.
  - PDF 31, `Interrupt Enable/Disable`: `that wont allow interrupt` (missing apostrophe in `won't`).
  - PDF 32, `Interrupt Enable/Disable`: `a new El instruction` (lowercase `l` instead of `I` in `EI`).
  - PDF 32–33, Table 1: `LD A,R instruction Execution` uses lowercase `instruction`; Comments column on PDF 33 reads `Maskable → Interrupt.` for `Accept NMI` and `IFF2 → Indicates completion of nonmaskable interrupt service routine.` for `RETN Instruction Execution`.
  - PDF 33, `CPU Response`: `as if it had recycled a restart instruction` (likely meant `executed`), and `Figures 9 and 10 on page 13` (Figure 10 is actually on printed page 14 / PDF 28).
  - PDF 34, `Mode 2`: `The upper eight bits of this pointer is formed` (subject-verb mismatch).
  - PDF 37, Figure 20: `256 Bytes RAM` ends at `04FFFh` (should be `04FFh`).
  - PDF 39, Figure 23: Page 1 reads `(1000 to 1FFFF)` and Page 0 reads `(0000 to 0FFFF)` (extra `F` digit).
  - PDF 40, Software Implementation Examples: `The main alternate and index registers` (missing comma), `18-bit data quantities` (should be `16-bit`), and `CPL (NOR)` (CPL is one's complement/NOT).
  - PDF 41, Example 3: `(two BCD digits/byte) The operation` (missing period).
  - PDF 44, Table 2 (`Bubble Listing`): OCR artifacts `goof` (`000f`), `0010` (`001d`), `jr pc, noex–$` (`nc`), `ld (ix+i), d` (`(ix+1)`), and wrapped `dd2a2600`.
  - PDF 45, Table 3 (`Multiply Listing`): OCR artifacts `if` (`1f`), `good` (`000d`), `goof` (`000f`), and stray space `ex de, h l;`.
  - PDF 48–50, Figures 25/26/28/29: Extra `Op Code` box labels in Figs 25, 26, and 28; Fig 29 third row reads `high-order Address to low-order Operand`.
  - PDF 50, Extended Addressing: `The parentheses always indicates` (subject-verb mismatch).
  - PDF 51, Register Addressing: `load the data in Register 6 into Register C` (OCR artifact for `Register B`).
  - PDF 53–61 (Ticket 37): Prose `contains no operand`, `18-bit`, `LID E, (IX + 8)`, `LID A, (6F 32h)`; Table 6 header `F` (for `H`) and stray `.` in row `(nn)`; Fig 35 stray `One or Two Bytes`; Table 7 `P1` (for `F1`), `F6/C6/D6/E6/DD E6/FD E6` PUSH opcodes (for `*5`), stray `.`; Fig 37 wrong `E6/07` diagram; Table 8 duplicate `DE` row (`D9`).
  - PDF 61–66 (Ticket 38): Table 9 reversed `(DE) → (HL)`, `LDIR, –`, `LDD` `Inc HL and DE`, prose `1024 bits`; Table 10 `CPRI.`, `Repeat until)`, `WD` (for `CPD`), prose `CPl`; Table 11 headers `F` and `(lY+d)`, `ADD (HL)` `88` (for `86`), prose `effect`; Table 12 missing `)`; PDF 66 prose `Table 12` (for `Table 13`); Table 13 `DEC BC` `DB` (for `0B`).
  - PDF 67–72 (Ticket 39): Fig 39 headers `F`/`lY+d`, `RCL` (for `RLC`), `RRC` col `E` `CB 06` (`CB 0B`), `RCL` col `(HL)` `0E` (`06`); Table 14 (3-page merged) header `8` (for `B`), `C8`/`CS`/`C6`/`08` (for `CB`), `Rest Bit RES`, and 13 OCR hex typo clusters (incl. `DD` for `FD` on `(IY+d)` BIT 7 / RES 7).
  - PDF 72–78 (Ticket 40): Table 15 `Reg B¹0`, `JP C` `D8` (`DA`), `JP (HL)` `EB` (`E9`), `RE` (`RET`); PDF 74 `return instruction`, `nested interrupt.`; PDF 75 `IN A` missing `, (n)`; Table 18 `Register Indirect) (c)`, `IN A, (C)` `ED 7B` (`ED 78`), `INP`, `input & Inc Dec HL`; Table 19 printed caption literally `Table 19. 8-Bit Arithmetic and Logic` (Zilog copy-paste error for Output Group) + `11OUT*` prefixes; PDF 77 `six` (7 rows); Table 20 `Disable INT (EI)` (`DI`), `B bits from INTER device`.
  - PDF 79–84 (Ticket 41): PDF 79 abrupt `defined in`; Table 22 `N | Add/Subtract` omits `Flag`; PDF 80 `RLS, and RRS`, `Compliment`; PDF 81 `Decimal Adjust Accumulator Flag` repeats `N` flag, stray divider above `SUM`, `alike signs` before `+127`/`–64`; PDF 82 `set to1.`, italic `Bit b, r`; PDF 83 `twos-complement` vs `twos complement`, unmatched `)` in `T states).`, missing `is`; PDF 84 `LD r,n` and `LD I,A` spacing.
  - PDF 85–96 (Ticket 42, 8-Bit Load Group Batch 1): PDF 85 `r, ← r′`, `r, C` (for `r, r′`), `MHz E.T.`, `H Register` vs `E register`; PDF 86–87 `LD r,n` spacing, italic `E`; PDF 89 `4 MHz E.T.` `2.50` (actual `4.75`); PDF 91 `r ← (IY+D)`, `(lY+d)` (lowercase `l`); PDF 96 `LID (IX + 6h), C`.
  - PDF 97–111 (Ticket 43, 8-Bit Load Group Batch 2): PDF 97–98 `(lY+d)`, `resister r`, `2A15` (missing `h`); PDF 101 `2.50` (actual `4.75`), missing `IY`; PDF 107 garbled `LD (3141h), AD7h`; PDF 108 `A ← 1` (for `I`), `MHz E.T.`; PDF 109–111 `MHz E.T.`, `LD I,A`.
  - PDF 112–136 (Ticket 44, 16-Bit Load Group): PDF 114 `The n integer`; PDF 120 `IYl ← nn)` (missing `(`); PDF 121 `LD (B2291 – 1), HL`; PDF 133 `Pair | r` (for `qq`); PDF 136 `IYH ← (SP – X1)` (for `SP+1`).
  - PDF 137–157 (Ticket 45, Exchange, Block Transfer, and Search Group): PDF 139 `AF` vs `AF′`; PDF 144 `BC contains 6H`; PDF 147 `11111h`; PDF 150–151 omitted `C is not affected.`, `DC contains 0000h`; PDF 156–157 `after each data transfer`, `borrow form bit 4`.
  - PDF 158–185 (Ticket 46, 8-Bit Arithmetic Group): PDF 165 `ADC A, (IX+d)` prints `1 1 0 1 1 1 1 0` (`DE`) beside `DD`; PDF 170/172/174 `P/V` flag typos; PDF 172 duplicate `AND (IX+d)` row; PDF 174 `48h (0100 0100)`; PDF 176 `XOR s` register `A` prints `1l1`; PDF 178 `PN flag`.
  - PDF 218–255 (Ticket 50, Rotate and Shift Group): PDF 220 `RLCA` `contains:`; PDF 221–222 `RLA` repeated `Condition Bits Affected.` line; PDF 232 `RLC (IX+d)` `memory location 1022h` (for `1002h`); PDF 233–251 `(lY+d)` lowercase `l`; PDF 238–239 `RRC m` `OE` (letter O for `0`) side hex label. Also note 3 bit-flow diagrams (`RLA`, `RRC m`, `RR m`) were embedded rasters in the source PDF and have since been replaced with crisp vector SVGs (`images/op-{rla,rrc-m,rr-m}.svg`) derived from their vector SVG twins (`op-rl-m.svg`, `op-rrca.svg`, `op-rra.svg`) alongside the other 13 vector SVGs.
  - PDF 256–274 (Ticket 51, Bit Set, Reset, and Test Group): PDF 257 `BIT b, r` `4 MHz E.T.` `4.50` (actual `2.00`); PDF 259–260 `BIT b, (HL)` missing overbar on `Z ← (HL)b`, row `111` prints `1` (for `7`), `12 (4, 4, 4) 4`, `H is reset.` (for `N`), `444h` (for `4444h`); PDF 263–264 `BIT b, (IY+d)` `(lY+d)`, `H is reset.`; PDF 273–274 `RES b, m` `sb ← 0`, `RES b, rn`, `M Cycles` `4` (for `2`), `register 0` (for `Register D`).
  - PDF 275–293 (Ticket 54, Jump Group): PDF 277–278 `CPD` (for `CPU`); PDF 283–284 `JR NC, e` `M Cycles` `7` (for `2`); PDF 285–286 `JR Z ,$ + 5`; PDF 287/290 lowercase `pc`; PDF 292–293 `DJNZ, e` `LD 8, 80`, `LID A, (HL)`, `CP ODH`.
  - PDF 294–307 (Ticket 55, Call and Return Group): PDF 296 `IA48h`; PDF 297–298 `CALL cc, nn` `011 Carry (C)` Relevant Flag printed as `Z`, `1448h`; PDF 299 `RET` omitted phrase in Description; PDF 303 `RETI` `IE0` (for `IEO`); PDF 304–305 `RETN` garbled duplicate fragment & duplicated paragraph; PDF 306–307 `RST p` omits `Condition Bits Affected` section in source PDF and prints 7-bit `1101111` (for `11011111`).
  - PDF 308–330 (Ticket 56, Input and Output Group): PDF 309 `4 MHz LT.` (for `E.T.`); PDF 310 `IN r (C)` missing comma; PDF 318 `INDR` garbled Operation `B ← 131, HL ← HL1`; PDF 320 `OUT (01h)` (missing `, A`); PDF 324 `OUTI` `100014`/`5914` (for `1000h`/`59h`); PDF 327 `OUTD` `16 (4, 5, 3. 4)`; PDF 330 `contain`.

## Table of Contents

Faithful TOC combined from PDF 5–10 (`Printed N = PDF N - 14` for body pages).

| Level | Title | Printed page | PDF page |
| --- | --- | --- | --- |
| Front | Revision History | iii | 3 |
| Front | Table of Contents | v | 5 |
| Front | List of Figures | xi | 11 |
| Front | List of Tables | xiii | 13 |
| 1 | Architectural Overview | 1 | 15 |
| 2 | CPU Register | 2 | 16 |
| 2 | Special-Purpose Registers | 2 | 16 |
| 3 | General Purpose Registers | 3 | 17 |
| 3 | Arithmetic Logic Unit | 4 | 18 |
| 3 | Instruction Register and CPU Control | 4 | 18 |
| 2 | Pin Functions | 5 | 19 |
| 2 | Timing | 7 | 21 |
| 3 | Instruction Fetch | 8 | 22 |
| 3 | Memory Read Or Write | 9 | 23 |
| 3 | Input or Output Cycles | 10 | 24 |
| 3 | Bus Request/Acknowledge Cycle | 11 | 25 |
| 3 | Interrupt Request/Acknowledge Cycle | 12 | 26 |
| 3 | Nonmaskable Interrupt Response | 13 | 27 |
| 3 | HALT Exit | 14 | 28 |
| 3 | Power-Down Acknowledge Cycle | 15 | 29 |
| 3 | Power-Down Release Cycle | 16 | 30 |
| 2 | Interrupt Response | 17 | 31 |
| 3 | Interrupt Enable/Disable | 17 | 31 |
| 3 | CPU Response | 19 | 33 |
| 1 | Hardware and Software Implementation | 21 | 35 |
| 2 | Minimum System Hardware | 21 | 35 |
| 2 | Adding RAM | 22 | 36 |
| 2 | Memory Speed Control | 23 | 37 |
| 2 | Interfacing Dynamic Memories | 25 | 39 |
| 2 | Software Implementation Examples | 26 | 40 |
| 2 | Specific Z80 Instruction Examples | 27 | 41 |
| 2 | Programming Task Examples | 29 | 43 |
| 1 | Z80 CPU Instructions | 32 | 46 |
| 2 | Instruction Types | 32 | 46 |
| 2 | Addressing Modes | 34 | 48 |
| 3 | Immediate Addressing | 34 | 48 |
| 3 | Immediate Extended Addressing | 34 | 48 |
| 3 | Modified Page Zero Addressing | 35 | 49 |
| 3 | Relative Addressing | 35 | 49 |
| 3 | Extended Addressing | 36 | 50 |
| 3 | Indexed Addressing | 36 | 50 |
| 3 | Register Addressing | 37 | 51 |
| 3 | Implied Addressing | 37 | 51 |
| 3 | Register Indirect Addressing | 37 | 51 |
| 3 | Bit Addressing | 38 | 52 |
| 3 | Addressing Mode Combinations | 38 | 52 |
| 2 | Instruction Notation Summary | 39 | 53 |
| 2 | Instruction Op Codes | 40 | 54 |
| 3 | Load and Exchange | 41 | 55 |
| 3 | Block Transfer and Search | 47 | 61 |
| 3 | Arithmetic and Logical | 49 | 63 |
| 3 | Rotate and Shift | 53 | 67 |
| 3 | Bit Manipulation | 55 | 69 |
| 3 | Jump, Call, and Return | 58 | 72 |
| 3 | Input/Output | 61 | 75 |
| 3 | CPU Control Group | 63 | 77 |
| 1 | Z80 Instruction Set | 65 | 79 |
| 2 | Z80 Assembly Language | 65 | 79 |
| 2 | Z80 Status Indicator Flags | 65 | 79 |
| 3 | Carry Flag | 66 | 80 |
| 3 | Add/Subtract Flag | 66 | 80 |
| 3 | Decimal Adjust Accumulator Flag | 67 | 81 |
| 3 | Parity/Overflow Flag | 67 | 81 |
| 3 | Half Carry Flag | 68 | 82 |
| 3 | Zero Flag | 68 | 82 |
| 3 | Sign Flag | 69 | 83 |
| 2 | Z80 Instruction Description | 69 | 83 |
| 3 | Individual instructions (`LD r, r'` through `OTDR`) | 71–315 | 85–329 |
| Back | Customer Support | 317 | 331 |

*(Note: Individual instruction entries — 139 mnemonics from `LD r, r'` on printed 71 / PDF 85 through `OTDR` on printed 315 / PDF 329 — are grouped above for readability in the pilot map; exact per-instruction entries can be expanded from PDF 6–10 when converting the Instruction Set chapter.)*

## Progress

| File | PDF pages | Status |
| --- | --- | --- |
| `architectural-overview.md` | 15–18 | accepted |
| `pin-functions.md` | 18–21 | accepted |
| `timing.md` | 21–31 | written |
| `interrupt-response.md` | 31–34 | written |
| `hardware-and-software-implementation.md` | 35–45 | written |
| `instruction-types-and-addressing-modes.md` | 46–52 | written |
| `opcodes-notation-and-load-exchange.md` | 53–61 | written |
| `opcodes-block-and-arithmetic.md` | 61–66 | written |
| `opcodes-rotate-shift-and-bit.md` | 67–72 | written |
| `opcodes-jump-io-and-control.md` | 72–78 | written |
| `status-flags.md` | 79–84 | written |
| `instructions/ld-r-r-prime.md` | 85 | written |
| `instructions/ld-r-n.md` | 86–87 | written |
| `instructions/ld-r-hl-ind.md` | 88 | written |
| `instructions/ld-r-ix-d.md` | 89–90 | written |
| `instructions/ld-r-iy-d.md` | 91–92 | written |
| `instructions/ld-hl-ind-r.md` | 93–94 | written |
| `instructions/ld-ix-d-r.md` | 95–96 | written |
| `instructions/ld-iy-d-r.md` | 97–98 | written |
| `instructions/ld-hl-ind-n.md` | 99 | written |
| `instructions/ld-ix-d-n.md` | 100 | written |
| `instructions/ld-iy-d-n.md` | 101 | written |
| `instructions/ld-a-bc-ind.md` | 102 | written |
| `instructions/ld-a-de-ind.md` | 103 | written |
| `instructions/ld-a-nn-ind.md` | 104 | written |
| `instructions/ld-bc-ind-a.md` | 105 | written |
| `instructions/ld-de-ind-a.md` | 106 | written |
| `instructions/ld-nn-ind-a.md` | 107 | written |
| `instructions/ld-a-i.md` | 108 | written |
| `instructions/ld-a-r.md` | 109 | written |
| `instructions/ld-i-a.md` | 110 | written |
| `instructions/ld-r-a.md` | 111 | written |
| `instructions/ld-dd-nn.md` | 113 | written |
| `instructions/ld-ix-nn.md` | 114 | written |
| `instructions/ld-iy-nn.md` | 115 | written |
| `instructions/ld-hl-nn-ind.md` | 116 | written |
| `instructions/ld-dd-nn-ind.md` | 117–118 | written |
| `instructions/ld-ix-nn-ind.md` | 119 | written |
| `instructions/ld-iy-nn-ind.md` | 120 | written |
| `instructions/ld-nn-ind-hl.md` | 121 | written |
| `instructions/ld-nn-ind-dd.md` | 122–123 | written |
| `instructions/ld-nn-ind-ix.md` | 124 | written |
| `instructions/ld-nn-ind-iy.md` | 125 | written |
| `instructions/ld-sp-hl.md` | 126 | written |
| `instructions/ld-sp-ix.md` | 127 | written |
| `instructions/ld-sp-iy.md` | 128 | written |
| `instructions/push-qq.md` | 129–130 | written |
| `instructions/push-ix.md` | 131 | written |
| `instructions/push-iy.md` | 132 | written |
| `instructions/pop-qq.md` | 133–134 | written |
| `instructions/pop-ix.md` | 135 | written |
| `instructions/pop-iy.md` | 136 | written |
| `instructions/ex-de-hl.md` | 138 | written |
| `instructions/ex-af-af-prime.md` | 139 | written |
| `instructions/exx.md` | 140 | written |
| `instructions/ex-sp-ind-hl.md` | 141 | written |
| `instructions/ex-sp-ind-ix.md` | 142 | written |
| `instructions/ex-sp-ind-iy.md` | 143 | written |
| `instructions/ldi.md` | 144–145 | written |
| `instructions/ldir.md` | 146–147 | written |
| `instructions/ldd.md` | 148–149 | written |
| `instructions/lddr.md` | 150–151 | written |
| `instructions/cpi.md` | 152 | written |
| `instructions/cpir.md` | 153–154 | written |
| `instructions/cpd.md` | 155 | written |
| `instructions/cpdr.md` | 156–157 | written |
| `instructions/add-a-r.md` | 159–160 | written |
| `instructions/add-a-n.md` | 161 | written |
| `instructions/add-a-hl-ind.md` | 162 | written |
| `instructions/add-a-ix-d.md` | 163 | written |
| `instructions/add-a-iy-d.md` | 164 | written |
| `instructions/adc-a-s.md` | 165–166 | written |
| `instructions/sub-s.md` | 167–168 | written |
| `instructions/sbc-a-s.md` | 169–170 | written |
| `instructions/and-s.md` | 171–172 | written |
| `instructions/or-s.md` | 173–174 | written |
| `instructions/xor-s.md` | 175–176 | written |
| `instructions/cp-s.md` | 177–178 | written |
| `instructions/inc-r.md` | 179–180 | written |
| `instructions/inc-hl-ind.md` | 181 | written |
| `instructions/inc-ix-d.md` | 182 | written |
| `instructions/inc-iy-d.md` | 183 | written |
| `instructions/dec-m.md` | 184–185 | written |
| `instructions/daa.md` | 187–188 | written |
| `instructions/cpl.md` | 189 | written |
| `instructions/neg.md` | 190–191 | written |
| `instructions/ccf.md` | 192 | written |
| `instructions/scf.md` | 193 | written |
| `instructions/nop.md` | 194 | written |
| `instructions/halt.md` | 195 | written |
| `instructions/di.md` | 196 | written |
| `instructions/ei.md` | 197 | written |
| `instructions/im-0.md` | 198 | written |
| `instructions/im-1.md` | 199 | written |
| `instructions/im-2.md` | 200 | written |
| `instructions/add-hl-ss.md` | 202–203 | written |
| `instructions/adc-hl-ss.md` | 204–205 | written |
| `instructions/sbc-hl-ss.md` | 206–207 | written |
| `instructions/add-ix-pp.md` | 208–209 | written |
| `instructions/add-iy-rr.md` | 210–211 | written |
| `instructions/inc-ss.md` | 212 | written |
| `instructions/inc-ix.md` | 213 | written |
| `instructions/inc-iy.md` | 214 | written |
| `instructions/dec-ss.md` | 215 | written |
| `instructions/dec-ix.md` | 216 | written |
| `instructions/dec-iy.md` | 217 | written |
| `instructions/rlca.md` | 219–220 | written |
| `instructions/rla.md` | 221–222 | written |
| `instructions/rrca.md` | 223–224 | written |
| `instructions/rra.md` | 225–226 | written |
| `instructions/rlc-r.md` | 227–228 | written |
| `instructions/rlc-hl-ind.md` | 229–230 | written |
| `instructions/rlc-ix-d.md` | 231–232 | written |
| `instructions/rlc-iy-d.md` | 233–234 | written |
| `instructions/rl-m.md` | 235–237 | written |
| `instructions/rrc-m.md` | 238–240 | written |
| `instructions/rr-m.md` | 241–243 | written |
| `instructions/sla-m.md` | 244–246 | written |
| `instructions/sra-m.md` | 247–249 | written |
| `instructions/srl-m.md` | 250–251 | written |
| `instructions/rld.md` | 252–253 | written |
| `instructions/rrd.md` | 254–255 | written |
| `instructions/bit-b-r.md` | 257–258 | written |
| `instructions/bit-b-hl-ind.md` | 259–260 | written |
| `instructions/bit-b-ix-d.md` | 261–262 | written |
| `instructions/bit-b-iy-d.md` | 263–264 | written |
| `instructions/set-b-r.md` | 265–266 | written |
| `instructions/set-b-hl-ind.md` | 267–268 | written |
| `instructions/set-b-ix-d.md` | 269–270 | written |
| `instructions/set-b-iy-d.md` | 271–272 | written |
| `instructions/res-b-m.md` | 273–274 | written |
| `instructions/jp-nn.md` | 276 | written |
| `instructions/jp-cc-nn.md` | 277–278 | written |
| `instructions/jr-e.md` | 279–280 | written |
| `instructions/jr-c-e.md` | 281–282 | written |
| `instructions/jr-nc-e.md` | 283–284 | written |
| `instructions/jr-z-e.md` | 285–286 | written |
| `instructions/jr-nz-e.md` | 287–288 | written |
| `instructions/jp-hl-ind.md` | 289 | written |
| `instructions/jp-ix-ind.md` | 290 | written |
| `instructions/jp-iy-ind.md` | 291 | written |
| `instructions/djnz-e.md` | 292–293 | written |
| `instructions/call-nn.md` | 295–296 | written |
| `instructions/call-cc-nn.md` | 297–298 | written |
| `instructions/ret.md` | 299 | written |
| `instructions/ret-cc.md` | 300–301 | written |
| `instructions/reti.md` | 302–303 | written |
| `instructions/retn.md` | 304–305 | written |
| `instructions/rst-p.md` | 306–307 | written |
| `instructions/in-a-n-ind.md` | 309 | written |
| `instructions/in-r-c-ind.md` | 310–311 | written |
| `instructions/ini.md` | 312–313 | written |
| `instructions/inir.md` | 314–315 | written |
| `instructions/ind.md` | 316–317 | written |
| `instructions/indr.md` | 318–319 | written |
| `instructions/out-n-ind-a.md` | 320 | written |
| `instructions/out-c-ind-r.md` | 321–322 | written |
| `instructions/outi.md` | 323–324 | written |
| `instructions/otir.md` | 325–326 | written |
| `instructions/outd.md` | 327–328 | written |
| `instructions/otdr.md` | 329–330 | written |

## Page coverage

| PDF page | Span | File | Status |
| --- | --- | --- | --- |
| 15 | full | `architectural-overview.md` | accepted |
| 16 | full | `architectural-overview.md` | accepted |
| 17 | full | `architectural-overview.md` | accepted |
| 18 | until Pin Description | `architectural-overview.md` | accepted |
| 18 | from Pin Description | `pin-functions.md` | accepted |
| 19 | full | `pin-functions.md` | accepted |
| 20 | full | `pin-functions.md` | accepted |
| 21 | until Timing | `pin-functions.md` | accepted |
| 21 | from Timing | `timing.md` | written |
| 22 | full | `timing.md` | written |
| 23 | full | `timing.md` | written |
| 24 | full | `timing.md` | written |
| 25 | full | `timing.md` | written |
| 26 | full | `timing.md` | written |
| 27 | full | `timing.md` | written |
| 28 | full | `timing.md` | written |
| 29 | full | `timing.md` | written |
| 30 | full | `timing.md` | written |
| 31 | until Interrupt Response | `timing.md` | written |
| 31 | from Interrupt Response | `interrupt-response.md` | written |
| 32 | full | `interrupt-response.md` | written |
| 33 | full | `interrupt-response.md` | written |
| 34 | full | `interrupt-response.md` | written |
| 35 | full | `hardware-and-software-implementation.md` | written |
| 36 | full | `hardware-and-software-implementation.md` | written |
| 37 | full | `hardware-and-software-implementation.md` | written |
| 38 | full | `hardware-and-software-implementation.md` | written |
| 39 | full | `hardware-and-software-implementation.md` | written |
| 40 | full | `hardware-and-software-implementation.md` | written |
| 41 | full | `hardware-and-software-implementation.md` | written |
| 42 | full | `hardware-and-software-implementation.md` | written |
| 43 | full | `hardware-and-software-implementation.md` | written |
| 44 | full | `hardware-and-software-implementation.md` | written |
| 45 | full | `hardware-and-software-implementation.md` | written |
| 46 | full | `instruction-types-and-addressing-modes.md` | written |
| 47 | full | `instruction-types-and-addressing-modes.md` | written |
| 48 | full | `instruction-types-and-addressing-modes.md` | written |
| 49 | full | `instruction-types-and-addressing-modes.md` | written |
| 50 | full | `instruction-types-and-addressing-modes.md` | written |
| 51 | full | `instruction-types-and-addressing-modes.md` | written |
| 52 | full | `instruction-types-and-addressing-modes.md` | written |
| 53 | full | `opcodes-notation-and-load-exchange.md` | written |
| 54 | full | `opcodes-notation-and-load-exchange.md` | written |
| 55 | full | `opcodes-notation-and-load-exchange.md` | written |
| 56 | full | `opcodes-notation-and-load-exchange.md` | written |
| 57 | full | `opcodes-notation-and-load-exchange.md` | written |
| 58 | full | `opcodes-notation-and-load-exchange.md` | written |
| 59 | full | `opcodes-notation-and-load-exchange.md` | written |
| 60 | full | `opcodes-notation-and-load-exchange.md` | written |
| 61 | until Block Transfer and Search | `opcodes-notation-and-load-exchange.md` | written |
| 61 | from Block Transfer and Search | `opcodes-block-and-arithmetic.md` | written |
| 62 | full | `opcodes-block-and-arithmetic.md` | written |
| 63 | full | `opcodes-block-and-arithmetic.md` | written |
| 64 | full | `opcodes-block-and-arithmetic.md` | written |
| 65 | full | `opcodes-block-and-arithmetic.md` | written |
| 66 | full | `opcodes-block-and-arithmetic.md` | written |
| 67 | full | `opcodes-rotate-shift-and-bit.md` | written |
| 68 | full | `opcodes-rotate-shift-and-bit.md` | written |
| 69 | full | `opcodes-rotate-shift-and-bit.md` | written |
| 70 | full | `opcodes-rotate-shift-and-bit.md` | written |
| 71 | full | `opcodes-rotate-shift-and-bit.md` | written |
| 72 | until Jump, Call, and Return | `opcodes-rotate-shift-and-bit.md` | written |
| 72 | from Jump, Call, and Return | `opcodes-jump-io-and-control.md` | written |
| 73 | full | `opcodes-jump-io-and-control.md` | written |
| 74 | full | `opcodes-jump-io-and-control.md` | written |
| 75 | full | `opcodes-jump-io-and-control.md` | written |
| 76 | full | `opcodes-jump-io-and-control.md` | written |
| 77 | full | `opcodes-jump-io-and-control.md` | written |
| 78 | full | `opcodes-jump-io-and-control.md` | written |
| 79 | full | `status-flags.md` | written |
| 80 | full | `status-flags.md` | written |
| 81 | full | `status-flags.md` | written |
| 82 | full | `status-flags.md` | written |
| 83 | full | `status-flags.md` | written |
| 84 | full | `status-flags.md` | written |
| 85 | full | `instructions/ld-r-r-prime.md` | written |
| 86 | full | `instructions/ld-r-n.md` | written |
| 87 | full | `instructions/ld-r-n.md` | written |
| 88 | full | `instructions/ld-r-hl-ind.md` | written |
| 89 | full | `instructions/ld-r-ix-d.md` | written |
| 90 | full | `instructions/ld-r-ix-d.md` | written |
| 91 | full | `instructions/ld-r-iy-d.md` | written |
| 92 | full | `instructions/ld-r-iy-d.md` | written |
| 93 | full | `instructions/ld-hl-ind-r.md` | written |
| 94 | full | `instructions/ld-hl-ind-r.md` | written |
| 95 | full | `instructions/ld-ix-d-r.md` | written |
| 96 | full | `instructions/ld-ix-d-r.md` | written |
| 97 | full | `instructions/ld-iy-d-r.md` | written |
| 98 | full | `instructions/ld-iy-d-r.md` | written |
| 99 | full | `instructions/ld-hl-ind-n.md` | written |
| 100 | full | `instructions/ld-ix-d-n.md` | written |
| 101 | full | `instructions/ld-iy-d-n.md` | written |
| 102 | full | `instructions/ld-a-bc-ind.md` | written |
| 103 | full | `instructions/ld-a-de-ind.md` | written |
| 104 | full | `instructions/ld-a-nn-ind.md` | written |
| 105 | full | `instructions/ld-bc-ind-a.md` | written |
| 106 | full | `instructions/ld-de-ind-a.md` | written |
| 107 | full | `instructions/ld-nn-ind-a.md` | written |
| 108 | full | `instructions/ld-a-i.md` | written |
| 109 | full | `instructions/ld-a-r.md` | written |
| 110 | full | `instructions/ld-i-a.md` | written |
| 111 | full | `instructions/ld-r-a.md` | written |
| 112 | group divider (16-Bit Load Group) | `instructions/index.md` | written |
| 113 | full | `instructions/ld-dd-nn.md` | written |
| 114 | full | `instructions/ld-ix-nn.md` | written |
| 115 | full | `instructions/ld-iy-nn.md` | written |
| 116 | full | `instructions/ld-hl-nn-ind.md` | written |
| 117 | full | `instructions/ld-dd-nn-ind.md` | written |
| 118 | full | `instructions/ld-dd-nn-ind.md` | written |
| 119 | full | `instructions/ld-ix-nn-ind.md` | written |
| 120 | full | `instructions/ld-iy-nn-ind.md` | written |
| 121 | full | `instructions/ld-nn-ind-hl.md` | written |
| 122 | full | `instructions/ld-nn-ind-dd.md` | written |
| 123 | full | `instructions/ld-nn-ind-dd.md` | written |
| 124 | full | `instructions/ld-nn-ind-ix.md` | written |
| 125 | full | `instructions/ld-nn-ind-iy.md` | written |
| 126 | full | `instructions/ld-sp-hl.md` | written |
| 127 | full | `instructions/ld-sp-ix.md` | written |
| 128 | full | `instructions/ld-sp-iy.md` | written |
| 129 | full | `instructions/push-qq.md` | written |
| 130 | full | `instructions/push-qq.md` | written |
| 131 | full | `instructions/push-ix.md` | written |
| 132 | full | `instructions/push-iy.md` | written |
| 133 | full | `instructions/pop-qq.md` | written |
| 134 | full | `instructions/pop-qq.md` | written |
| 135 | full | `instructions/pop-ix.md` | written |
| 136 | full | `instructions/pop-iy.md` | written |
| 137 | group divider (Exchange, Block Transfer, and Search Group) | `instructions/index.md` | written |
| 138 | full | `instructions/ex-de-hl.md` | written |
| 139 | full | `instructions/ex-af-af-prime.md` | written |
| 140 | full | `instructions/exx.md` | written |
| 141 | full | `instructions/ex-sp-ind-hl.md` | written |
| 142 | full | `instructions/ex-sp-ind-ix.md` | written |
| 143 | full | `instructions/ex-sp-ind-iy.md` | written |
| 144 | full | `instructions/ldi.md` | written |
| 145 | full | `instructions/ldi.md` | written |
| 146 | full | `instructions/ldir.md` | written |
| 147 | full | `instructions/ldir.md` | written |
| 148 | full | `instructions/ldd.md` | written |
| 149 | full | `instructions/ldd.md` | written |
| 150 | full | `instructions/lddr.md` | written |
| 151 | full | `instructions/lddr.md` | written |
| 152 | full | `instructions/cpi.md` | written |
| 153 | full | `instructions/cpir.md` | written |
| 154 | full | `instructions/cpir.md` | written |
| 155 | full | `instructions/cpd.md` | written |
| 156 | full | `instructions/cpdr.md` | written |
| 157 | full | `instructions/cpdr.md` | written |
| 158 | group divider (8-Bit Arithmetic Group) | `instructions/index.md` | written |
| 159 | full | `instructions/add-a-r.md` | written |
| 160 | full | `instructions/add-a-r.md` | written |
| 161 | full | `instructions/add-a-n.md` | written |
| 162 | full | `instructions/add-a-hl-ind.md` | written |
| 163 | full | `instructions/add-a-ix-d.md` | written |
| 164 | full | `instructions/add-a-iy-d.md` | written |
| 165 | full | `instructions/adc-a-s.md` | written |
| 166 | full | `instructions/adc-a-s.md` | written |
| 167 | full | `instructions/sub-s.md` | written |
| 168 | full | `instructions/sub-s.md` | written |
| 169 | full | `instructions/sbc-a-s.md` | written |
| 170 | full | `instructions/sbc-a-s.md` | written |
| 171 | full | `instructions/and-s.md` | written |
| 172 | full | `instructions/and-s.md` | written |
| 173 | full | `instructions/or-s.md` | written |
| 174 | full | `instructions/or-s.md` | written |
| 175 | full | `instructions/xor-s.md` | written |
| 176 | full | `instructions/xor-s.md` | written |
| 177 | full | `instructions/cp-s.md` | written |
| 178 | full | `instructions/cp-s.md` | written |
| 179 | full | `instructions/inc-r.md` | written |
| 180 | full | `instructions/inc-r.md` | written |
| 181 | full | `instructions/inc-hl-ind.md` | written |
| 182 | full | `instructions/inc-ix-d.md` | written |
| 183 | full | `instructions/inc-iy-d.md` | written |
| 184 | full | `instructions/dec-m.md` | written |
| 185 | full | `instructions/dec-m.md` | written |
| 186 | group divider (General-Purpose Arithmetic and CPU Control Groups) | `instructions/index.md` | written |
| 187 | full | `instructions/daa.md` | written |
| 188 | full | `instructions/daa.md` | written |
| 189 | full | `instructions/cpl.md` | written |
| 190 | full | `instructions/neg.md` | written |
| 191 | full | `instructions/neg.md` | written |
| 192 | full | `instructions/ccf.md` | written |
| 193 | full | `instructions/scf.md` | written |
| 194 | full | `instructions/nop.md` | written |
| 195 | full | `instructions/halt.md` | written |
| 196 | full | `instructions/di.md` | written |
| 197 | full | `instructions/ei.md` | written |
| 198 | full | `instructions/im-0.md` | written |
| 199 | full | `instructions/im-1.md` | written |
| 200 | full | `instructions/im-2.md` | written |
| 201 | group divider (16-Bit Arithmetic Group) | `instructions/index.md` | written |
| 202 | full | `instructions/add-hl-ss.md` | written |
| 203 | full | `instructions/add-hl-ss.md` | written |
| 204 | full | `instructions/adc-hl-ss.md` | written |
| 205 | full | `instructions/adc-hl-ss.md` | written |
| 206 | full | `instructions/sbc-hl-ss.md` | written |
| 207 | full | `instructions/sbc-hl-ss.md` | written |
| 208 | full | `instructions/add-ix-pp.md` | written |
| 209 | full | `instructions/add-ix-pp.md` | written |
| 210 | full | `instructions/add-iy-rr.md` | written |
| 211 | full | `instructions/add-iy-rr.md` | written |
| 212 | full | `instructions/inc-ss.md` | written |
| 213 | full | `instructions/inc-ix.md` | written |
| 214 | full | `instructions/inc-iy.md` | written |
| 215 | full | `instructions/dec-ss.md` | written |
| 216 | full | `instructions/dec-ix.md` | written |
| 217 | full | `instructions/dec-iy.md` | written |
| 218 | group divider (Rotate and Shift Group) | `instructions/index.md` | written |
| 219 | full | `instructions/rlca.md` | written |
| 220 | full | `instructions/rlca.md` | written |
| 221 | full | `instructions/rla.md` | written |
| 222 | full | `instructions/rla.md` | written |
| 223 | full | `instructions/rrca.md` | written |
| 224 | full | `instructions/rrca.md` | written |
| 225 | full | `instructions/rra.md` | written |
| 226 | full | `instructions/rra.md` | written |
| 227 | full | `instructions/rlc-r.md` | written |
| 228 | full | `instructions/rlc-r.md` | written |
| 229 | full | `instructions/rlc-hl-ind.md` | written |
| 230 | full | `instructions/rlc-hl-ind.md` | written |
| 231 | full | `instructions/rlc-ix-d.md` | written |
| 232 | full | `instructions/rlc-ix-d.md` | written |
| 233 | full | `instructions/rlc-iy-d.md` | written |
| 234 | full | `instructions/rlc-iy-d.md` | written |
| 235 | full | `instructions/rl-m.md` | written |
| 236 | full | `instructions/rl-m.md` | written |
| 237 | full | `instructions/rl-m.md` | written |
| 238 | full | `instructions/rrc-m.md` | written |
| 239 | full | `instructions/rrc-m.md` | written |
| 240 | full | `instructions/rrc-m.md` | written |
| 241 | full | `instructions/rr-m.md` | written |
| 242 | full | `instructions/rr-m.md` | written |
| 243 | full | `instructions/rr-m.md` | written |
| 244 | full | `instructions/sla-m.md` | written |
| 245 | full | `instructions/sla-m.md` | written |
| 246 | full | `instructions/sla-m.md` | written |
| 247 | full | `instructions/sra-m.md` | written |
| 248 | full | `instructions/sra-m.md` | written |
| 249 | full | `instructions/sra-m.md` | written |
| 250 | full | `instructions/srl-m.md` | written |
| 251 | full | `instructions/srl-m.md` | written |
| 252 | full | `instructions/rld.md` | written |
| 253 | full | `instructions/rld.md` | written |
| 254 | full | `instructions/rrd.md` | written |
| 255 | full | `instructions/rrd.md` | written |
| 256 | group divider (Bit Set, Reset, and Test Group) | `instructions/index.md` | written |
| 257 | full | `instructions/bit-b-r.md` | written |
| 258 | full | `instructions/bit-b-r.md` | written |
| 259 | full | `instructions/bit-b-hl-ind.md` | written |
| 260 | full | `instructions/bit-b-hl-ind.md` | written |
| 261 | full | `instructions/bit-b-ix-d.md` | written |
| 262 | full | `instructions/bit-b-ix-d.md` | written |
| 263 | full | `instructions/bit-b-iy-d.md` | written |
| 264 | full | `instructions/bit-b-iy-d.md` | written |
| 265 | full | `instructions/set-b-r.md` | written |
| 266 | full | `instructions/set-b-r.md` | written |
| 267 | full | `instructions/set-b-hl-ind.md` | written |
| 268 | full | `instructions/set-b-hl-ind.md` | written |
| 269 | full | `instructions/set-b-ix-d.md` | written |
| 270 | full | `instructions/set-b-ix-d.md` | written |
| 271 | full | `instructions/set-b-iy-d.md` | written |
| 272 | full | `instructions/set-b-iy-d.md` | written |
| 273 | full | `instructions/res-b-m.md` | written |
| 274 | full | `instructions/res-b-m.md` | written |
| 275 | group divider (Jump Group) | `instructions/index.md` | written |
| 276 | full | `instructions/jp-nn.md` | written |
| 277 | full | `instructions/jp-cc-nn.md` | written |
| 278 | full | `instructions/jp-cc-nn.md` | written |
| 279 | full | `instructions/jr-e.md` | written |
| 280 | full | `instructions/jr-e.md` | written |
| 281 | full | `instructions/jr-c-e.md` | written |
| 282 | full | `instructions/jr-c-e.md` | written |
| 283 | full | `instructions/jr-nc-e.md` | written |
| 284 | full | `instructions/jr-nc-e.md` | written |
| 285 | full | `instructions/jr-z-e.md` | written |
| 286 | full | `instructions/jr-z-e.md` | written |
| 287 | full | `instructions/jr-nz-e.md` | written |
| 288 | full | `instructions/jr-nz-e.md` | written |
| 289 | full | `instructions/jp-hl-ind.md` | written |
| 290 | full | `instructions/jp-ix-ind.md` | written |
| 291 | full | `instructions/jp-iy-ind.md` | written |
| 292 | full | `instructions/djnz-e.md` | written |
| 293 | full | `instructions/djnz-e.md` | written |
| 294 | group divider (Call and Return Group) | `instructions/index.md` | written |
| 295 | full | `instructions/call-nn.md` | written |
| 296 | full | `instructions/call-nn.md` | written |
| 297 | full | `instructions/call-cc-nn.md` | written |
| 298 | full | `instructions/call-cc-nn.md` | written |
| 299 | full | `instructions/ret.md` | written |
| 300 | full | `instructions/ret-cc.md` | written |
| 301 | full | `instructions/ret-cc.md` | written |
| 302 | full | `instructions/reti.md` | written |
| 303 | full | `instructions/reti.md` | written |
| 304 | full | `instructions/retn.md` | written |
| 305 | full | `instructions/retn.md` | written |
| 306 | full | `instructions/rst-p.md` | written |
| 307 | full | `instructions/rst-p.md` | written |
| 308 | group divider (Input and Output Group) | `instructions/index.md` | written |
| 309 | full | `instructions/in-a-n-ind.md` | written |
| 310 | full | `instructions/in-r-c-ind.md` | written |
| 311 | full | `instructions/in-r-c-ind.md` | written |
| 312 | full | `instructions/ini.md` | written |
| 313 | full | `instructions/ini.md` | written |
| 314 | full | `instructions/inir.md` | written |
| 315 | full | `instructions/inir.md` | written |
| 316 | full | `instructions/ind.md` | written |
| 317 | full | `instructions/ind.md` | written |
| 318 | full | `instructions/indr.md` | written |
| 319 | full | `instructions/indr.md` | written |
| 320 | full | `instructions/out-n-ind-a.md` | written |
| 321 | full | `instructions/out-c-ind-r.md` | written |
| 322 | full | `instructions/out-c-ind-r.md` | written |
| 323 | full | `instructions/outi.md` | written |
| 324 | full | `instructions/outi.md` | written |
| 325 | full | `instructions/otir.md` | written |
| 326 | full | `instructions/otir.md` | written |
| 327 | full | `instructions/outd.md` | written |
| 328 | full | `instructions/outd.md` | written |
| 329 | full | `instructions/otdr.md` | written |
| 330 | full | `instructions/otdr.md` | written |
