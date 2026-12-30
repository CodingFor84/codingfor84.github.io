---
title: Hardware Layer
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "14-15"
printedPages: "4-5"
section: Hardware Layer
pageCoverage: "14 full; 15 until heading Z80 RAM Structure"
flags:
  - "Fig. 2.3 appears on PDF 14 before Fig. 2.2 on PDF 15 (original numbering)"
  - "Fig. 2.3 crop --bbox 125,408,270,122; Fig. 2.2 crop --bbox 125,128,205,72"
---

# Hardware Layer

Loading and debugging an application requires a general understanding of the memory layout of the calculator.

Other manuals and guides cover TI-83 Plus operation including keys, screens, menus, etc. This discussion covers the TI-83 Plus internal hardware components — Zilog Z80™ CPU, RAM, and Flash ROM.

## Z80 CPU and Memory

The TI-83 Plus uses a Z80 processor with a 64K byte logical address space. To provide more than 64K bytes of physical RAM, this logical memory space is divided into four 16K byte pages (see Fig. 2.3). Physical memory is also divided into two 16K byte pages (see Fig. 2.3), and a physical page is mapped into each logical page as it is needed.

There are two types of physical memory in the calculator — Z80 RAM and Flash ROM. The following sections address the composition, structure, and uses of these memory types.

- Z80 Logical Memory Space
  The Z80 logical memory size is 64K bytes, which is divided into four 16K byte pages — `0000h` to `3FFFh`, `4000h` to `7FFFh`, `8000h` to `BFFFh`, and `C000h` to `FFFFh`. A physical memory page is mapped into each logical page.

  ![Fig. 2.3: Z80 Memory Space](images/fig-2-3-z80-memory-space.svg)

  The 16K byte address space from `0000h` to `3FFFh` is ROM page 0 from the Flash ROM. It is always present.

  The 16K byte address space from `4000h` to `7FFFh` is used for swapping a 16K byte ROM page from the Flash ROM. This allows the TI-83 Plus system to extend beyond its 64K byte physical addressing capabilities.

- Z80 Physical RAM Structure

  TI-83 Plus physical RAM consists of 32K bytes starting at address `8000h`.

  ![Fig. 2.2: TI-83 Plus RAM](images/fig-2-2-ti-83-plus-ram.svg)

::: info TI-84+ / TI-84+ SE note
- **CPU speed:** Switchable between 6 MHz and 15 MHz via hardware port `$20` or `B_CALL SetExSpeed`.
- **Physical RAM:** 128 KB (8 × 16 KB pages) on earlier hardware revisions, or 48 KB (3 × 16 KB pages) on later revisions. Only 32 KB (2 pages) is mapped into `$8000`–`$FFFF` at once, leaving ~24 KB of User RAM.
- **Flash ROM:** 1 MB (64 × 16 KB pages) on the TI-84+, and 2 MB (128 × 16 KB pages) on the TI-84+ SE.
- **Extra hardware:** Mini-USB OTG port alongside the 2.5 mm I/O port, programmable crystal timers, and a Real-Time Clock (RTC).
:::
