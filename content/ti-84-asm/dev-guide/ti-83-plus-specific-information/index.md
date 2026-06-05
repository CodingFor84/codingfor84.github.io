---
title: TI-83 Plus Specific Information
chapterNumber: 2
sourcePages: "3-120"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
---

# TI-83 Plus Specific Information

This chapter covers the calculator architecture, memory layout, system RAM, user RAM, and the developer-facing routines that sit on top of those layers.

The visible title omits the source chapter number, but the number remains in frontmatter so later cross-reference and breadcrumb automation can still locate the correct chapter.

## Pages in This Chapter

- [Architecture and Hardware](./architecture-and-hardware) (source pages 3-11)
- [System Development Environment](./system-development-environment) (source pages 11-12)
- [System RAM and System Variables](./system-ram-and-system-variables) (source pages 13-22; includes full Table 2.1 System Flags)
- [User RAM and Variable Structures](./user-ram-and-variable-structures) (source ~22-26)
- [Variable Naming Conventions](./variable-naming-conventions) (source 26-33)
- [Accessing User Variables Stored in RAM](./accessing-user-variables-stored-in-ram) (source 33-51; covers search, create, store, recall, delete, archive, archived access without unarchiving, manipulation, resizing)
- [Symbol Table Structure](./symbol-table-structure) (source 52-57)
- [Floating Point Stack (FPS)](./floating-point-stack) (source 57-64)
- [Keyboard](./keyboard) (source 64-71)
- [Display](./display) (source 71-84)
- [Graphing and Drawing](./graphing-and-drawing) (source 84-91)
- [Indicators, APD, and Link](./indicators-apd-link) (source 91-99)
- [Error Handlers](./error-handlers) (source 99-102)
- [Math Utilities](./math-utilities) (source 102-108)
- [Parse, Temporary Variables, and Localization](./parse-temporaries-localization) (source 108-114)
- [Application Entry and Exit](./application-entry-and-exit) (source 115-120)

## Notes on Conversion

- The page split follows the TOC and the early chapter 2 hierarchy.
- Figures and tables from the source are converted in grouped chunks.
- Images for diagrams (e.g. Fig. 2.1 architecture pyramid, Fig. 2.4 RAM structure, Flash ROM charts) are pending extraction or recreation.
- 2026 correction pass: restored full Tables 2.11/2.12 + archive example code (accessing-user-variables-stored-in-ram), full routine tables + address diagram (floating-point-stack), full math Tables 2.17-2.23 (math-utilities), Put Away Code example + prose (application-entry-and-exit), Language Table 2.25 (parse-...), fixed all "See the source" abbreviations and matrix byte example. Used pdf-find + pdf-extract + md-search for location/verification on every fix. All per AGENTS.md learnings.
- Stub / thin content issue identified and partially remediated: Several "Drivers" and late Ch2 pages (keyboard, display, graphing-and-drawing, indicators-apd-link, error-handlers, plus partials in symbol-table-structure, parse-temporaries, application-entry-and-exit) were created as high-level outlines / TOC skeletons with one-sentence subs, "Routines like X...", "See the ... section / TI83plus.inc / source", and image refs but little actual routine tables, prose, code examples, warnings, or flag details from the body text. Line counts were very low relative to claimed source page ranges (e.g. keyboard 25 lines for "64-71", display ~50 for "71-84", graphing 35 for "84-91"). This was the same root cause as earlier abbreviation problems. Keyboard and display were expanded with full extracted content (poll/GetKey details + examples + flags + scan grid for keyboard; utility table + warning + home screen mapping for display). The other stubs remain to be treated the same way. Source page numbers in frontmatter often reflect TOC entries; actual dense body text (with Figs, tables, code) lives on later reader pages — always use pdf-find.sh first. Progress summaries had overstated "full X-Y" for these based on split plan + TOC rather than verified MD content. See AGENTS.md for the new "Bulk pass stub creation" learning.
