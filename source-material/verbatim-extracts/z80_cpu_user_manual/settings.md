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
- **Vector figures:** Diagrams (Figures 1, 2, 3, and likely most diagrams in the manual) are vector drawings absent from `pdfimages -list`. Crop with `crop_figure.py --bbox` (diagram-only, white background) and place the caption as Markdown directly underneath (`Figure N. Title {.caption}`). Note `crop_figure.py --suggest` does not match `Figure N.` (expects `Fig. N:` / `Figure N:`), so measure bounding boxes from XML coordinates + `pdftoppm` ink bounds.
- **Active-low overbar signal notation (PILOT CONVENTION — FLAG FOR CEO REVIEW):** The PDF draws overbars directly over active-low signal names (e.g., MREQ, IORQ, RD, WR, M1, RFSH, HALT, WAIT, INT, NMI, RESET, BUSREQ, BUSACK), which `pdftotext` strips completely. You MUST inspect the rendered page PNGs (`pdftoppm`) to catch every overbar.
  - **Pilot convention used:** Inline HTML `<span style="text-decoration: overline">SIGNAL</span>` (e.g., `<span style="text-decoration: overline">MREQ</span>`).
  - **Rationale:** Renders as a true overline standalone in VitePress without custom CSS, handles partial overbars unambiguously (`B/<span style="text-decoration: overline">W</span>`), and keeps plain signal names (`MREQ`) intact for grep.
  - **Reversible:** If Simon prefers compact ASCII notation (e.g., `/MREQ` or `~MREQ`) for raw Markdown readability/token efficiency, a single regex swap can convert `<span style="text-decoration: overline">X</span>` → `/X` (or `~X`).
- **FrameMaker footer label drift:** Even-page footers sometimes display the parent chapter name instead of the active subsection (e.g., PDF 20 footer says `Architectural Overview` during `Pin Functions`; PDF 22 footer says `Architectural Overview` during `Timing`).
- **Pilot section boundary quirk (`Pin Description` on PDF 18):** PDF 18 (printed 4) ends with a short `Pin Description` heading and one lead-in sentence referencing Figure 3. Per Ticket 34 scope, it stays at the end of `architectural-overview.md` (`PDF 15–18`). Flag for Simon in case he prefers merging `Pin Description` into `pin-functions.md`.
- **Source PDF typos / diagram inconsistencies noticed in pilot (preserved verbatim, not silently fixed):**
  - PDF 15, Figure 1: Left control box contains stray vertical `I` / `n` characters in the original PDF vector graphic.
  - PDF 16, Figure 2: Alternate Register Set lists `B'` in both columns of row 2 (`B C | B' B'`) where `C'` belongs.
  - PDF 18, General Purpose Registers: `programing` (missing second `m`).
  - PDF 18, Instruction Register and CPU Control: `The control sections performs this function` (subject-verb mismatch).
  - PDF 19, Figure 3 vs. PDF 20 prose: Figure 3 labels pin 25 as `BUSRQ` (with overbar) and pin 6 as `CLK` (with overbar); prose heading on PDF 20 uses `BUSREQ` and prose heading on PDF 21 uses `CLK` without an overbar.
  - PDF 20, `BUSREQ` paragraph: The first prose occurrence (`BUSREQ forces...`) lacks an overbar, while the next two occurrences (`BUSREQ is normally...`, `Extended BUSREQ periods...`) have overbars.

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
| `architectural-overview.md` | 15–18 | written |
| `pin-functions.md` | 19–21 | written |
| `timing.md` | 21–… | none |

## Page coverage

| PDF page | Span | File | Status |
| --- | --- | --- | --- |
| 15 | full | `architectural-overview.md` | written |
| 16 | full | `architectural-overview.md` | written |
| 17 | full | `architectural-overview.md` | written |
| 18 | full | `architectural-overview.md` | written |
| 19 | full | `pin-functions.md` | written |
| 20 | full | `pin-functions.md` | written |
| 21 | until Timing | `pin-functions.md` | written |
| 21 | from Timing | `timing.md` | none |
