---
title: Architecture and Hardware
chapterNumber: 2
sourcePages: "3-11"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# Architecture and Hardware

## Architecture

Fig. 2.1 represents the TI-83 Plus architecture, which is composed of several layers and elements.

![Fig. 2.1: TI-83 Plus Architecture](../images/fig-2-1-architecture.png)

(See the diagram above for the pyramid with Programming at top, then Tools and Utilities, Drivers, Hardware at bottom.)

The **Hardware layer** contains the functional components of the unit — the Z80 processor, Random Access Memory (RAM), Flash ROM (also called Flash), Read Only Memory (ROM), and TI BASIC (not included in this guide).

The **Drivers layer** contains assembly language-controlled functions such as the keypad, battery, display, and input/output.

The **Tools and Utilities layer** contains the elements that provide text, drawing tools, and utility routines.

The **Programming layer** contains the user interface — screen, keyboard, and the basic unit functionality. In addition, it provides the capability to load TI BASIC programs (keystroke), assembly programs that execute in RAM, and application programs that execute in Flash ROM.

This chapter explains the Hardware layer, Drivers layer, and Tools and Utilities layer. Chapter 3 explains the Programming layer.

## Hardware Layer

Loading and debugging an application requires a general understanding of the memory layout of the calculator.

Other manuals and guides cover TI-83 Plus operation including keys, screens, menus, etc. This discussion covers the TI-83 Plus internal hardware components -- `Zilog Z80TM` CPU, RAM, and Flash ROM.

### Z80 CPU and Memory

The TI-83 Plus uses a Z80 processor with a 64K byte logical address space. To provide more than 64K bytes of physical RAM, this logical memory space is divided into four 16K byte pages (see Fig. 2.3). Physical memory is also divided into two 16K byte pages (see Fig. 2.3), and a physical page is mapped into each logical page as it is needed.

There are two types of physical memory in the calculator -- Z80 RAM and Flash ROM. The following sections address the composition, structure, and uses of these memory types.

The logical address space is divided into four 16K pages:

| Range | Purpose |
| --- | --- |
| `0000h` to `3FFFh` | 16K Always Flash ROM Page 0 |
| `4000h` to `7FFFh` | 16K RAM Page 0,1 or Flash ROM Pages 0-31 |
| `8000h` to `BFFFh` | 16K RAM Page 0,1 or Flash ROM Pages 0-31 |
| `C000h` to `FFFFh` | 16K Always RAM Page 0 |

The 16K byte address space from 0000h to 3FFFh is ROM page 0 from the Flash ROM. It is always present.

The 16K byte address space from 4000h to 7FFFh is used for swapping a 16K byte ROM page from the Flash ROM. This allows the TI-83 Plus system to extend beyond its 64K byte physical addressing capabilities.

### Z80 Physical RAM Structure

TI-83 Plus physical RAM consists of 32K bytes starting at address 8000h.

| Region | Notes |
| --- | --- |
| `8000h` to `BFFFh` | Page 2 |
| `C000h` to `FFFFh` | Page 3 |

### Z80 RAM Structure

The TI-83 Plus has 32K bytes of RAM. The system code partitions the RAM into a number of areas, which it uses to maintain different types of information. Applications that need RAM must reuse some of the RAM not currently in use by the system code. They must request an allocation from the system code User RAM area. Fig. 2.4 shows how RAM is partitioned.

| Area | Growth Direction | Purpose |
| --- | --- | --- |
| System RAM | Fixed Size |  |
| User RAM | Grows Up |  |
| Temporary RAM | Grows Up |  |
| Floating Point Stack | Grows Up |  |
| Free RAM |  |  |
| Operator Stack | Grows Down |  |
| Symbol Table | Grows Down |  |
| Hardware Stack | Fixed Size |  |

Fig. 2.4 shows the addresses of Z80 logical address space. RAM is always mapped into the 32K space beginning at logical address from `8000h` to `FFFFh`. The areas (System RAM and Hardware Stack) at each end of RAM are fixed size. All other areas are dynamic. The positions of the areas in RAM with respect to each other never changes and never overlaps; however, their sizes grow and shrink and boundaries move as the calculator operates. The area labelled Free RAM is a leftover area. As the other areas grow, they push into the Free RAM area making it smaller. As the other areas shrink, the Free RAM area gets larger.

Following is a brief overview of each of these areas in RAM.

#### System RAM

This area contains system pre-allocated RAM structures.

- System Flags (Modes, Indicators)
- System Variables (for example, `Xmin`, `Ymin`...)
- OP1 through OP6 RAM Registers
- Memory Pointers
- Safe RAM Locations for Applications Use
- State Monitor Control RAM
- Graph Backup Screen -- bit image
- Utility Backup Screens (two) -- bit image
- Text Backup Screen

#### User RAM

Variables created by the calculator user are stored in User RAM. Each variable stored in User RAM has a Symbol Table entry associated with it.

#### Temporary RAM

This area is used during equation parsing and execution. It contains the data for the temporary variables that are created during parser execution. Some applications may need to perform housekeeping of this area if they invoke the equation parser and if temporary variables are returned as a result.

#### Floating Point Stack

This area is used during equation parsing and execution. It provides temporary storage outside the User RAM area.

#### Free RAM

This is the RAM that is currently not in use. The arrows in Fig. 2.4 show that the structures below and above Free RAM grow toward it.

::: info Note
Applications should never use this area. Information about which RAM areas are available for applications will be provided, as well as how to create variables for long-term storage of data.
:::

#### Operator Stack

This area of RAM is used by the system code for math expression evaluation and equation parsing (execution). No detailed description of this RAM area is provided since applications do not use the Operator Stack.

#### Symbol Table

This area of RAM is used to keep track of all of the variables, resident in both RAM and Flash ROM. The names, data types, pointers to the data, and where the variables reside in RAM or in Flash ROM (archived) are stored in the Symbol Table.

#### Hardware Stack

This is the area to which the Z80 Stack Pointers (SP) register points. This stack area is 400 bytes. The Hardware Stack starts at address `FFFFh` and it grows from high to low memory.

There are no safeguards against overflowing the stack and corrupting other RAM areas. The amount of space allocated for the stack should be sufficient for applications needs. Applications should avoid the use of recursive routines that can easily and quickly overflow the Hardware Stack. The Hardware Stack should not be used for saving large amounts of data. Using the Hardware Stack to save register values upon entry to routines should not cause problems.

None of the TI-83 Plus system routines use recursion that will overflow the Hardware Stack.

### Flash ROM Structure

The TI-83 Plus Flash ROM is composed of 512K bytes divided into 32 pages, each of which is 16K bytes in size. Fig. 2.5 represents the Flash ROM structure.

![Fig. 2.5: TI-83 Plus Flash ROM Structure](../images/fig-2-5-flash-rom-structure.png)

The detailed layout (from the figure) shows memory mapping with specific address ranges, pages, and sizes:

```
Addr      Page(s)   Size     Area
---------------------------------------------
00000     03 – 00   64 K     OS
          07 – 04   64K      OS
          0B – 08   64K      SWAP/USER DATA
          0F – 0C   64K      SWAP/USER APPS/DATA
          13 – 10   64 K     USER APPS/DATA
          15 – 14   32K      USER APPS/DATA
          17 – 16   32 K     CERTIFICATE LIST
          1B – 18   64K      OS
          1D – 1C   32K      SYSTEM PRIVILEGED
          1E        16K      CERTIFICATION
7FFFF     1F        16K      BOOT
```

**Legend:**
- SWAP and/or User APPS Area
- Update System (OS) Area
- Fixed Area — changeable only by TI

The TI-83 Plus Silver Edition Flash ROM is composed of 2048K (2M) bytes divided into 128 pages, each of which is 16K bytes in size. The structure is generally the same as the TI-83 Plus except for the inclusion of 96 additional 16K pages (24 additional 64K sectors).

The TI-83 Plus Flash structure chart (Fig. 2.5) is correct up to page `14h`; at that point, the TI-83 Plus Silver Edition includes more data pages. The TI-83 Plus Silver Edition also has OS residing at the high 8 pages of Flash, `78h...7Fh`. The TI-83 Plus high memory is `18h...1Fh`.

High-level areas:

| Area | Purpose |
| --- | --- |
| Boot area | BOOT |
| Certification area | CERTIFICATION |
| Operating system area | OS |
| Certificate list area | CERTIFICATE LIST |
| User apps/data area | USER APPS/DATA |
| Swap area | SWAP/USER APPS/DATA |

The explanations of some Flash ROM areas below are for informational purposes only.

### Boot (Code) Area

This area contains the following unalterable items.

- Boot-strap code
- System initialization code
- Software validation routine
- Program download routine
- Software product ID
- Product code update loader

### Certification Area

This area contains program authentication information.

- Calculator serial number
- Unit certificate public key
- Date-stamp public key
- Date-stamp certificate
- Unit certificate and license status
- Group certificates

### Operating System (OS) Area

This area contains the operating system of the calculator -- math, display, keyboard, I/O, etc. routines.

### Certificate List Area

This area contains a list of unit certificates for the specific calculator.

### User APPS (Calculator Software Applications)/Data Area

This area is shared by applications and variables archived by the user for long-term storage.

### Swap Area/User APPS/Data Area

This area is dynamically allocated for use by the system as needed in the space indicated in Fig. 2.5 and 2.5b.
