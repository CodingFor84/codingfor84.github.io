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
| `LD (IY+d), r` | 97–98 | 83–84 | [ld-iy-d-r.md](ld-iy-d-r.md) | written |
| `LD (HL), n` | 99 | 85 | [ld-hl-ind-n.md](ld-hl-ind-n.md) | written |
| `LD (IX+d), n` | 100 | 86 | [ld-ix-d-n.md](ld-ix-d-n.md) | written |
| `LD (IY+d), n` | 101 | 87 | [ld-iy-d-n.md](ld-iy-d-n.md) | written |
| `LD A, (BC)` | 102 | 88 | [ld-a-bc-ind.md](ld-a-bc-ind.md) | written |
| `LD A, (DE)` | 103 | 89 | [ld-a-de-ind.md](ld-a-de-ind.md) | written |
| `LD A, (nn)` | 104 | 90 | [ld-a-nn-ind.md](ld-a-nn-ind.md) | written |
| `LD (BC), A` | 105 | 91 | [ld-bc-ind-a.md](ld-bc-ind-a.md) | written |
| `LD (DE), A` | 106 | 92 | [ld-de-ind-a.md](ld-de-ind-a.md) | written |
| `LD (nn), A` | 107 | 93 | [ld-nn-ind-a.md](ld-nn-ind-a.md) | written |
| `LD A, I` | 108 | 94 | [ld-a-i.md](ld-a-i.md) | written |
| `LD A, R` | 109 | 95 | [ld-a-r.md](ld-a-r.md) | written |
| `LD I,A` | 110 | 96 | [ld-i-a.md](ld-i-a.md) | written |
| `LD R, A` | 111 | 97 | [ld-r-a.md](ld-r-a.md) | written |

## 16-Bit Load Group

| Instruction | PDF pages | Printed pages | File | Status |
| --- | --- | --- | --- | --- |
| `LD dd, nn` | 113 | 99 | [ld-dd-nn.md](ld-dd-nn.md) | written |
| `LD IX, nn` | 114 | 100 | [ld-ix-nn.md](ld-ix-nn.md) | written |
| `LD IY, nn` | 115 | 101 | [ld-iy-nn.md](ld-iy-nn.md) | written |
| `LD HL, (nn)` | 116 | 102 | [ld-hl-nn-ind.md](ld-hl-nn-ind.md) | written |
| `LD dd, (nn)` | 117–118 | 103–104 | [ld-dd-nn-ind.md](ld-dd-nn-ind.md) | written |
| `LD IX, (nn)` | 119 | 105 | [ld-ix-nn-ind.md](ld-ix-nn-ind.md) | written |
| `LD IY, (nn)` | 120 | 106 | [ld-iy-nn-ind.md](ld-iy-nn-ind.md) | written |
| `LD (nn), HL` | 121 | 107 | [ld-nn-ind-hl.md](ld-nn-ind-hl.md) | written |
| `LD (nn), dd` | 122–123 | 108–109 | [ld-nn-ind-dd.md](ld-nn-ind-dd.md) | written |
| `LD (nn), IX` | 124 | 110 | [ld-nn-ind-ix.md](ld-nn-ind-ix.md) | written |
| `LD (nn), IY` | 125 | 111 | [ld-nn-ind-iy.md](ld-nn-ind-iy.md) | written |
| `LD SP, HL` | 126 | 112 | [ld-sp-hl.md](ld-sp-hl.md) | written |
| `LD SP, IX` | 127 | 113 | [ld-sp-ix.md](ld-sp-ix.md) | written |
| `LD SP, IY` | 128 | 114 | [ld-sp-iy.md](ld-sp-iy.md) | written |
| `PUSH qq` | 129–130 | 115–116 | [push-qq.md](push-qq.md) | written |
| `PUSH IX` | 131 | 117 | [push-ix.md](push-ix.md) | written |
| `PUSH IY` | 132 | 118 | [push-iy.md](push-iy.md) | written |
| `POP qq` | 133–134 | 119–120 | [pop-qq.md](pop-qq.md) | written |
| `POP IX` | 135 | 121 | [pop-ix.md](pop-ix.md) | written |
| `POP IY` | 136 | 122 | [pop-iy.md](pop-iy.md) | written |

## Exchange, Block Transfer, and Search Group

| Instruction | PDF pages | Printed pages | File | Status |
| --- | --- | --- | --- | --- |
| `EX DE, HL` | 138 | 124 | [ex-de-hl.md](ex-de-hl.md) | written |
| `EX AF, AF'` | 139 | 125 | [ex-af-af-prime.md](ex-af-af-prime.md) | written |
| `EXX` | 140 | 126 | [exx.md](exx.md) | written |
| `EX (SP), HL` | 141 | 127 | [ex-sp-ind-hl.md](ex-sp-ind-hl.md) | written |
| `EX (SP), IX` | 142 | 128 | [ex-sp-ind-ix.md](ex-sp-ind-ix.md) | written |
| `EX (SP), IY` | 143 | 129 | [ex-sp-ind-iy.md](ex-sp-ind-iy.md) | written |
| `LDI` | 144–145 | 130–131 | [ldi.md](ldi.md) | written |
| `LDIR` | 146–147 | 132–133 | [ldir.md](ldir.md) | written |
| `LDD` | 148–149 | 134–135 | [ldd.md](ldd.md) | written |
| `LDDR` | 150–151 | 136–137 | [lddr.md](lddr.md) | written |
| `CPI` | 152 | 138 | [cpi.md](cpi.md) | written |
| `CPIR` | 153–154 | 139–140 | [cpir.md](cpir.md) | written |
| `CPD` | 155 | 141 | [cpd.md](cpd.md) | written |
| `CPDR` | 156–157 | 142–143 | [cpdr.md](cpdr.md) | written |

## 8-Bit Arithmetic Group

| Instruction | PDF pages | Printed pages | File | Status |
| --- | --- | --- | --- | --- |
| `ADD A, r` | 159–160 | 145–146 | [add-a-r.md](add-a-r.md) | written |
| `ADD A, n` | 161 | 147 | [add-a-n.md](add-a-n.md) | written |
| `ADD A, (HL)` | 162 | 148 | [add-a-hl-ind.md](add-a-hl-ind.md) | written |
| `ADD A, (IX + d)` | 163 | 149 | [add-a-ix-d.md](add-a-ix-d.md) | written |
| `ADD A, (IY + d)` | 164 | 150 | [add-a-iy-d.md](add-a-iy-d.md) | written |
| `ADC A, s` | 165–166 | 151–152 | [adc-a-s.md](adc-a-s.md) | written |
| `SUB s` | 167–168 | 153–154 | [sub-s.md](sub-s.md) | written |
| `SBC A, s` | 169–170 | 155–156 | [sbc-a-s.md](sbc-a-s.md) | written |
| `AND s` | 171–172 | 157–158 | [and-s.md](and-s.md) | written |
| `OR s` | 173–174 | 159–160 | [or-s.md](or-s.md) | written |
| `XOR s` | 175–176 | 161–162 | [xor-s.md](xor-s.md) | written |
| `CP s` | 177–178 | 163–164 | [cp-s.md](cp-s.md) | written |
| `INC r` | 179–180 | 165–166 | [inc-r.md](inc-r.md) | written |
| `INC (HL)` | 181 | 167 | [inc-hl-ind.md](inc-hl-ind.md) | written |
| `INC (IX+d)` | 182 | 168 | [inc-ix-d.md](inc-ix-d.md) | written |
| `INC (IY+d)` | 183 | 169 | [inc-iy-d.md](inc-iy-d.md) | written |
| `DEC m` | 184–185 | 170–171 | [dec-m.md](dec-m.md) | written |

*(72 instructions written covering PDF 85–185 / printed 71–171 across the first 4 instruction groups. Remaining 7 groups covering PDF 186–330 / printed 172–316 are queued next.)*
