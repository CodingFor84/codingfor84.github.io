# Z80 Instruction Set — Index

Verbatim instruction reference cards extracted from `z80_cpu_user_manual.pdf` (Zilog UM008011-0816, Aug 2016), grouped by Z80 instruction group.

## 8-Bit Load Group

| Instruction | PDF pages | Printed pages | File | Status |
| --- | --- | --- | --- | --- |
| `LD r, r'` | 85 | 71 | [ld-r-r-prime.md](ld-r-r-prime.md) | written |
| `LD r,n` | 86–87 | 72–73 | [ld-r-n.md](ld-r-n.md) | written |
| `LD r, (HL)` | 88 | 74 | [ld-r-hl-ind.md](ld-r-hl-ind.md) | written |
| `LD r, (IX+d)` | 89–90 | 75–76 | [ld-r-ix-d.md](ld-r-ix-d.md) | written |
| `LD r, (IY+d)` | 91–92 | 77–78 | [ld-r-iy-d.md](ld-r-iy-d.md) | written |
| `LD (HL), r` | 93–94 | 79–80 | [ld-hl-ind-r.md](ld-hl-ind-r.md) | written |
| `LD (IX+d), r` | 95–96 | 81–82 | [ld-ix-d-r.md](ld-ix-d-r.md) | written |
| `LD (IY+d), r` | — | 83 | — | pending |
| `LD (HL), n` | — | 85 | — | pending |
| `LD (IX+d), n` | — | 86 | — | pending |
| `LD (IY+d), n` | — | 87 | — | pending |
| `LD A, (BC)` | — | 88 | — | pending |
| `LD A, (DE)` | — | 89 | — | pending |
| `LD A, (nn)` | — | 90 | — | pending |
| `LD (BC), A` | — | 91 | — | pending |
| `LD (DE), A` | — | 92 | — | pending |
| `LD (nn), A` | — | 93 | — | pending |
| `LD A, I` | — | 94 | — | pending |
| `LD A, R` | — | 95 | — | pending |
| `LD I,A` | — | 96 | — | pending |
| `LD R, A` | — | 97 | — | pending |

*(Batch 1 covers the first 7 instructions — PDF 85–96, printed 71–82. The remaining 14 instructions in the 8-Bit Load Group are listed from the manual TOC on PDF 7 / printed vii and are pending future batches.)*
