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

## General-Purpose Arithmetic and CPU Control Groups

| Instruction | PDF pages | Printed pages | File | Status |
| --- | --- | --- | --- | --- |
| `DAA` | 187–188 | 173–174 | [daa.md](daa.md) | written |
| `CPL` | 189 | 175 | [cpl.md](cpl.md) | written |
| `NEG` | 190–191 | 176–177 | [neg.md](neg.md) | written |
| `CCF` | 192 | 178 | [ccf.md](ccf.md) | written |
| `SCF` | 193 | 179 | [scf.md](scf.md) | written |
| `NOP` | 194 | 180 | [nop.md](nop.md) | written |
| `HALT` | 195 | 181 | [halt.md](halt.md) | written |
| `DI` | 196 | 182 | [di.md](di.md) | written |
| `EI` | 197 | 183 | [ei.md](ei.md) | written |
| `IM 0` | 198 | 184 | [im-0.md](im-0.md) | written |
| `IM 1` | 199 | 185 | [im-1.md](im-1.md) | written |
| `IM 2` | 200 | 186 | [im-2.md](im-2.md) | written |

## 16-Bit Arithmetic Group

| Instruction | PDF pages | Printed pages | File | Status |
| --- | --- | --- | --- | --- |
| `ADD HL, ss` | 202–203 | 188–189 | [add-hl-ss.md](add-hl-ss.md) | written |
| `ADC HL, ss` | 204–205 | 190–191 | [adc-hl-ss.md](adc-hl-ss.md) | written |
| `SBC HL, ss` | 206–207 | 192–193 | [sbc-hl-ss.md](sbc-hl-ss.md) | written |
| `ADD IX, pp` | 208–209 | 194–195 | [add-ix-pp.md](add-ix-pp.md) | written |
| `ADD IY, rr` | 210–211 | 196–197 | [add-iy-rr.md](add-iy-rr.md) | written |
| `INC ss` | 212 | 198 | [inc-ss.md](inc-ss.md) | written |
| `INC IX` | 213 | 199 | [inc-ix.md](inc-ix.md) | written |
| `INC IY` | 214 | 200 | [inc-iy.md](inc-iy.md) | written |
| `DEC ss` | 215 | 201 | [dec-ss.md](dec-ss.md) | written |
| `DEC IX` | 216 | 202 | [dec-ix.md](dec-ix.md) | written |
| `DEC IY` | 217 | 203 | [dec-iy.md](dec-iy.md) | written |

## Rotate and Shift Group

| Instruction | PDF pages | Printed pages | File | Status |
| --- | --- | --- | --- | --- |
| `RLCA` | 219–220 | 205–206 | [rlca.md](rlca.md) | written |
| `RLA` | 221–222 | 207–208 | [rla.md](rla.md) | written |
| `RRCA` | 223–224 | 209–210 | [rrca.md](rrca.md) | written |
| `RRA` | 225–226 | 211–212 | [rra.md](rra.md) | written |
| `RLC r` | 227–228 | 213–214 | [rlc-r.md](rlc-r.md) | written |
| `RLC (HL)` | 229–230 | 215–216 | [rlc-hl-ind.md](rlc-hl-ind.md) | written |
| `RLC (IX+d)` | 231–232 | 217–218 | [rlc-ix-d.md](rlc-ix-d.md) | written |
| `RLC (IY+d)` | 233–234 | 219–220 | [rlc-iy-d.md](rlc-iy-d.md) | written |
| `RL m` | 235–237 | 221–223 | [rl-m.md](rl-m.md) | written |
| `RRC m` | 238–240 | 224–226 | [rrc-m.md](rrc-m.md) | written |
| `RR m` | 241–243 | 227–229 | [rr-m.md](rr-m.md) | written |
| `SLA m` | 244–246 | 230–232 | [sla-m.md](sla-m.md) | written |
| `SRA m` | 247–249 | 233–235 | [sra-m.md](sra-m.md) | written |
| `SRL m` | 250–251 | 236–237 | [srl-m.md](srl-m.md) | written |
| `RLD` | 252–253 | 238–239 | [rld.md](rld.md) | written |
| `RRD` | 254–255 | 240–241 | [rrd.md](rrd.md) | written |

## Bit Set, Reset, and Test Group

| Instruction | PDF pages | Printed pages | File | Status |
| --- | --- | --- | --- | --- |
| `BIT b, r` | 257–258 | 243–244 | [bit-b-r.md](bit-b-r.md) | written |
| `BIT b, (HL)` | 259–260 | 245–246 | [bit-b-hl-ind.md](bit-b-hl-ind.md) | written |
| `BIT b, (IX+d)` | 261–262 | 247–248 | [bit-b-ix-d.md](bit-b-ix-d.md) | written |
| `BIT b, (IY+d)` | 263–264 | 249–250 | [bit-b-iy-d.md](bit-b-iy-d.md) | written |
| `SET b, r` | 265–266 | 251–252 | [set-b-r.md](set-b-r.md) | written |
| `SET b, (HL)` | 267–268 | 253–254 | [set-b-hl-ind.md](set-b-hl-ind.md) | written |
| `SET b, (IX+d)` | 269–270 | 255–256 | [set-b-ix-d.md](set-b-ix-d.md) | written |
| `SET b, (IY+d)` | 271–272 | 257–258 | [set-b-iy-d.md](set-b-iy-d.md) | written |
| `RES b, m` | 273–274 | 259–260 | [res-b-m.md](res-b-m.md) | written |

## Jump Group

| Instruction | PDF pages | Printed pages | File | Status |
| --- | --- | --- | --- | --- |
| `JP nn` | 276 | 262 | [jp-nn.md](jp-nn.md) | written |
| `JP cc, nn` | 277–278 | 263–264 | [jp-cc-nn.md](jp-cc-nn.md) | written |
| `JR e` | 279–280 | 265–266 | [jr-e.md](jr-e.md) | written |
| `JR C, e` | 281–282 | 267–268 | [jr-c-e.md](jr-c-e.md) | written |
| `JR NC, e` | 283–284 | 269–270 | [jr-nc-e.md](jr-nc-e.md) | written |
| `JR Z, e` | 285–286 | 271–272 | [jr-z-e.md](jr-z-e.md) | written |
| `JR NZ, e` | 287–288 | 273–274 | [jr-nz-e.md](jr-nz-e.md) | written |
| `JP (HL)` | 289 | 275 | [jp-hl-ind.md](jp-hl-ind.md) | written |
| `JP (IX)` | 290 | 276 | [jp-ix-ind.md](jp-ix-ind.md) | written |
| `JP (IY)` | 291 | 277 | [jp-iy-ind.md](jp-iy-ind.md) | written |
| `DJNZ, e` | 292–293 | 278–279 | [djnz-e.md](djnz-e.md) | written |

## Call and Return Group

| Instruction | PDF pages | Printed pages | File | Status |
| --- | --- | --- | --- | --- |
| `CALL nn` | 295–296 | 281–282 | [call-nn.md](call-nn.md) | written |
| `CALL cc, nn` | 297–298 | 283–284 | [call-cc-nn.md](call-cc-nn.md) | written |
| `RET` | 299 | 285 | [ret.md](ret.md) | written |
| `RET cc` | 300–301 | 286–287 | [ret-cc.md](ret-cc.md) | written |
| `RETI` | 302–303 | 288–289 | [reti.md](reti.md) | written |
| `RETN` | 304–305 | 290–291 | [retn.md](retn.md) | written |
| `RST p` | 306–307 | 292–293 | [rst-p.md](rst-p.md) | written |

## Input and Output Group

| Instruction | PDF pages | Printed pages | File | Status |
| --- | --- | --- | --- | --- |
| `IN A, (n)` | 309 | 295 | [in-a-n-ind.md](in-a-n-ind.md) | written |
| `IN r (C)` | 310–311 | 296–297 | [in-r-c-ind.md](in-r-c-ind.md) | written |
| `INI` | 312–313 | 298–299 | [ini.md](ini.md) | written |
| `INIR` | 314–315 | 300–301 | [inir.md](inir.md) | written |
| `IND` | 316–317 | 302–303 | [ind.md](ind.md) | written |
| `INDR` | 318–319 | 304–305 | [indr.md](indr.md) | written |
| `OUT (n), A` | 320 | 306 | [out-n-ind-a.md](out-n-ind-a.md) | written |
| `OUT (C), r` | 321–322 | 307–308 | [out-c-ind-r.md](out-c-ind-r.md) | written |
| `OUTI` | 323–324 | 309–310 | [outi.md](outi.md) | written |
| `OTIR` | 325–326 | 311–312 | [otir.md](otir.md) | written |
| `OUTD` | 327–328 | 313–314 | [outd.md](outd.md) | written |
| `OTDR` | 329–330 | 315–316 | [otdr.md](otdr.md) | written |

*(All 150 instructions written and independently verified covering PDF 85–330 / printed 71–316 across all 11 Z80 instruction groups.)*
