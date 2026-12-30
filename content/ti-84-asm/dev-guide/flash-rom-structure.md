---
title: Flash ROM Structure
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "18-21"
printedPages: "8-11"
section: Flash ROM Structure
pageCoverage: "18-20 full; 21 until heading System Development Environment"
flags:
  - "Fig. 2.5 and Fig. 2.5b are drawn charts (pdfimages empty). dump_table_grid sees the colored bars as a 1-column table; shipped as cropped SVGs, not HTML tables"
  - "Fig. 2.5 crop --bbox 50,145,380,580 includes the legend under the caption"
  - "Fig. 2.5b crop --bbox 70,175,520,530; crop_figure --suggest missed it because the caption wraps onto two lines"
  - "Silver Edition caption in the PDF is Fig. 2.5b: TI-83 Plus Silver / Edition Flash ROM structure (lowercase structure)"
---

# Flash ROM Structure

The TI-83 Plus Flash ROM is composed of 512K bytes divided into 32 pages, each of which is 16K bytes in size. Fig. 2.5 represents the Flash ROM structure.

![Fig. 2.5: TI-83 Plus Flash ROM Structure](images/fig-2-5-flash-rom-structure.svg)

The TI-83 Plus Silver Edition Flash ROM is composed of 2048K (2M) bytes divided into 128 pages, each of which is 16K bytes in size. The structure is generally the same as the TI-83 Plus except for the inclusion of 96 additional 16K pages (24 additional 64K sectors).

The TI-83 Plus Flash structure chart (Fig. 2.5) is correct up to page `14h`; at that point, the TI-83 Plus Silver Edition includes more data pages. The TI-83 Plus Silver Edition also has OS residing at the high 8 pages of Flash, `78h`…`7Fh`. The TI-83 Plus high memory is `18h`… `1Fh`.

![Fig. 2.5b: TI-83 Plus Silver Edition Flash ROM structure](images/fig-2-5b-silver-edition-flash-rom.svg)

::: info TI-84+ / TI-84+ SE note
- **TI-84+:** 1 MB Flash ROM (64 × 16 KB pages), ~480 KB of user archive space, and OS/boot high pages at `38h`–`3Fh`.
- **TI-84+ SE:** 2 MB Flash ROM (128 × 16 KB pages), ~1.5 MB of user archive space, and OS/boot high pages at `78h`–`7Fh` (matching Fig. 2.5b).
:::

The explanations of some Flash ROM areas below are for informational purposes only.

## Boot (Code) Area

This area contains the following unalterable items.

- Boot-strap code
- System initialization code
- Software validation routine
- Program download routine
- Software product ID
- Product code update loader

## Certification Area

This area contains program authentication information.

- Calculator serial number
- Unit certificate public key
- Date-stamp public key
- Date-stamp certificate
- Unit certificate and license status
- Group certificates

## Operating System (OS) Area

This area contains the operating system of the calculator — math, display, keyboard, I/O, etc. routines.

## Certificate List Area

This area contains a list of unit certificates for the specific calculator.

## User APPS (Calculator Software Applications)/Data Area

This area is shared by applications and variables archived by the user for long-term storage.

## Swap Area/User APPS/Data Area

This area is dynamically allocated for use by the system as needed in the space indicated in Fig. 2.5 and 2.5b.
