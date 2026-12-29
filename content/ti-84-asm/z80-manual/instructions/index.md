---
title: Z80 Instruction Set
---

# Z80 Instruction Set

Complete reference for all 150 Z80 CPU instructions. New to the bit-box diagrams? See [How to Read Z80 Opcode & Register Tables](../reading-opcode-tables).

## 8-Bit Load

| Instruction | Operation |
| --- | --- |
| [`LD r, r'`](ld-r-r-prime) | r ← r′ |
| [`LD r, n`](ld-r-n) | r ← n |
| [`LD r, (HL)`](ld-r-hl-ind) | r ← (HL) |
| [`LD r, (IX+d)`](ld-r-ix-d) | r ← (IX+d) |
| [`LD r, (IY+d)`](ld-r-iy-d) | r ← (IY+d) |
| [`LD (HL), r`](ld-hl-ind-r) | (HL) ← r |
| [`LD (IX+d), r`](ld-ix-d-r) | (IX+d) ← r |
| [`LD (IY+d), r`](ld-iy-d-r) | (IY+d) ← r |
| [`LD (HL), n`](ld-hl-ind-n) | (HL) ← n |
| [`LD (IX+d), n`](ld-ix-d-n) | (IX+d) ← n |
| [`LD (IY+d), n`](ld-iy-d-n) | (IY+d) ← n |
| [`LD A, (BC)`](ld-a-bc-ind) | A ← (BC) |
| [`LD A, (DE)`](ld-a-de-ind) | A ← (DE) |
| [`LD A, (nn)`](ld-a-nn-ind) | A ← (nn) |
| [`LD (BC), A`](ld-bc-ind-a) | (BC) ← A |
| [`LD (DE), A`](ld-de-ind-a) | (DE) ← A |
| [`LD (nn), A`](ld-nn-ind-a) | (nn) ← A |
| [`LD A, I`](ld-a-i) | A ← I |
| [`LD A, R`](ld-a-r) | A ← R |
| [`LD I, A`](ld-i-a) | I ← A |
| [`LD R, A`](ld-r-a) | R ← A |

## 16-Bit Load

| Instruction | Operation |
| --- | --- |
| [`LD dd, nn`](ld-dd-nn) | dd ← nn |
| [`LD IX, nn`](ld-ix-nn) | IX ← nn |
| [`LD IY, nn`](ld-iy-nn) | IY ← nn |
| [`LD HL, (nn)`](ld-hl-nn-ind) | H ← (nn+1), L ← (nn) |
| [`LD dd, (nn)`](ld-dd-nn-ind) | ddh ← (nn+1) ddl ← (nn) |
| [`LD IX, (nn)`](ld-ix-nn-ind) | IXh ← (nn+1), IXl ← (nn) |
| [`LD IY, (nn)`](ld-iy-nn-ind) | IYh ← (nn+1), IYl ← nn) |
| [`LD (nn), HL`](ld-nn-ind-hl) | (nn+1) ← H, (nn) ← L |
| [`LD (nn), dd`](ld-nn-ind-dd) | (nn+1) ← ddh, (nn) ← ddl |
| [`LD (nn), IX`](ld-nn-ind-ix) | (nn+1) ← IXh, (nn) ← IXl |
| [`LD (nn), IY`](ld-nn-ind-iy) | (nn+1) ← IYh, (nn) ← IYl |
| [`LD SP, HL`](ld-sp-hl) | SP ← HL |
| [`LD SP, IX`](ld-sp-ix) | SP ← IX |
| [`LD SP, IY`](ld-sp-iy) | SP ← IY |
| [`PUSH qq`](push-qq) | (SP – 2) ← qqL, (SP – 1) ← qqH |
| [`PUSH IX`](push-ix) | (SP – 2) ← IXL, (SP – 1) ← IXH |
| [`PUSH IY`](push-iy) | (SP – 2) ← IYL, (SP – 1) ← IYH |
| [`POP qq`](pop-qq) | qqH ← (SP+1), qqL ← (SP) |
| [`POP IX`](pop-ix) | IXH ← (SP+1), IXL ← (SP) |
| [`POP IY`](pop-iy) | IYH ← (SP – X1), IYL ← (SP) |

## Exchange, Block Transfer, and Search

| Instruction | Operation |
| --- | --- |
| [`EX DE, HL`](ex-de-hl) | DE ↔ HL |
| [`EX AF, AF'`](ex-af-af-prime) | AF ↔ AF' |
| [`EXX`](exx) | (BC) ↔ (BC′), (DE) ↔ (DE′), (HL) ↔ (HL′) |
| [`EX (SP), HL`](ex-sp-ind-hl) | H ↔ (SP+1), L ↔ (SP) |
| [`EX (SP), IX`](ex-sp-ind-ix) | IXH ↔ (SP+1), IXL ↔ (SP) |
| [`EX (SP), IY`](ex-sp-ind-iy) | IYH ↔ (SP+1), IYL ↔ (SP) |
| [`LDI`](ldi) | (DE) ← (HL), DE ← DE + 1, HL ← HL + 1, BC ← BC − 1 |
| [`LDIR`](ldir) | repeat {(DE) ← (HL), DE ← DE + 1, HL ← HL + 1, BC ← BC − 1} while (BC ≠ 0) |
| [`LDD`](ldd) | (DE) ← (HL), DE ← DE − 1, HL ← HL− 1, BC ← BC− 1 |
| [`LDDR`](lddr) | (DE) ← (HL), DE ← DE − 1, HL ← HL − 1, BC ← BC − 1 |
| [`CPI`](cpi) | A − (HL), HL ← HL +1, BC ← BC − 1 |
| [`CPIR`](cpir) | A − (HL), HL ← HL+1, BC ← BC − 1 |
| [`CPD`](cpd) | A − (HL), HL ← HL − 1, BC ← BC − 1 |
| [`CPDR`](cpdr) | A − (HL), HL ← HL − 1, BC ← BC − 1 |

## 8-Bit Arithmetic

| Instruction | Operation |
| --- | --- |
| [`ADD A, r`](add-a-r) | A ← A + r |
| [`ADD A, n`](add-a-n) | A ← A + n |
| [`ADD A, (HL)`](add-a-hl-ind) | A ← A + (HL) |
| [`ADD A, (IX + d)`](add-a-ix-d) | A ← A + (IX+d) |
| [`ADD A, (IY + d)`](add-a-iy-d) | A ← A + (IY+d) |
| [`ADC A, s`](adc-a-s) | A ← A + s + CY |
| [`SUB s`](sub-s) | A ← A – s |
| [`SBC A, s`](sbc-a-s) | A ← A – s – CY |
| [`AND s`](and-s) | A ← A ∧ s |
| [`OR s`](or-s) | A ← A ∨ s |
| [`XOR s`](xor-s) | A ← A ⊕ s |
| [`CP s`](cp-s) | A – s |
| [`INC r`](inc-r) | r ← r + 1 |
| [`INC (HL)`](inc-hl-ind) | (HL) ← (HL) + 1 |
| [`INC (IX+d)`](inc-ix-d) | (IX+d) ← (IX+d) + 1 |
| [`INC (IY+d)`](inc-iy-d) | (lY+d) ← (lY+d) + 1 |
| [`DEC m`](dec-m) | m ← m – 1 |

## General-Purpose Arithmetic and CPU Control

| Instruction | Operation |
| --- | --- |
| [`DAA`](daa) | @ |
| [`CPL`](cpl) | A ← [A]{.overline} |
| [`NEG`](neg) | A ← 0 – A |
| [`CCF`](ccf) | CY ← [CY]{.overline} |
| [`SCF`](scf) | CY ← 1 |
| [`NOP`](nop) | — |
| [`HALT`](halt) | — |
| [`DI`](di) | IFF ← 0 |
| [`EI`](ei) | IFF ← 1 |
| [`IM 0`](im-0) | Set Interrupt Mode 0 |
| [`IM 1`](im-1) | Set Interrupt Mode 1 |
| [`IM 2`](im-2) | Set Interrupt Mode 2 |

## 16-Bit Arithmetic

| Instruction | Operation |
| --- | --- |
| [`ADD HL, ss`](add-hl-ss) | HL ← HL + ss |
| [`ADC HL, ss`](adc-hl-ss) | HL ← HL + ss + CY |
| [`SBC HL, ss`](sbc-hl-ss) | HL ← HL – ss – CY |
| [`ADD IX, pp`](add-ix-pp) | IX ← IX + pp |
| [`ADD IY, rr`](add-iy-rr) | IY ← IY + rr |
| [`INC ss`](inc-ss) | ss ← ss + 1 |
| [`INC IX`](inc-ix) | IX ← IX + 1 |
| [`INC IY`](inc-iy) | IY ← IY + 1 |
| [`DEC ss`](dec-ss) | ss ← ss – 1 |
| [`DEC IX`](dec-ix) | IX ← IX – 1 |
| [`DEC IY`](dec-iy) | IY ← IY– 1 |

## Rotate and Shift

| Instruction | Operation |
| --- | --- |
| [`RLCA`](rlca) | ![RLCA bit-flow diagram: bit 7 of Accumulator A rotates to CY and wraps to bit 0](../images/op-rlca.svg) |
| [`RLA`](rla) | ![RLA bit-flow diagram: Accumulator A rotates left through CY](../images/op-rla.svg) |
| [`RRCA`](rrca) | ![RRCA bit-flow diagram: bit 0 of Accumulator A rotates to CY and wraps to bit 7](../images/op-rrca.svg) |
| [`RRA`](rra) | ![RRA bit-flow diagram: Accumulator A rotates right through CY](../images/op-rra.svg) |
| [`RLC r`](rlc-r) | ![RLC r bit-flow diagram: bit 7 of register r rotates to CY and wraps to bit 0](../images/op-rlc-r.svg) |
| [`RLC (HL)`](rlc-hl-ind) | ![RLC (HL) bit-flow diagram: bit 7 of (HL) rotates to CY and wraps to bit 0](../images/op-rlc-hl-ind.svg) |
| [`RLC (IX+d)`](rlc-ix-d) | ![RLC (IX+d) bit-flow diagram: bit 7 of (IX+d) rotates to CY and wraps to bit 0](../images/op-rlc-ix-d.svg) |
| [`RLC (IY+d)`](rlc-iy-d) | ![RLC (IY+d) bit-flow diagram: bit 7 of (IY+d) rotates to CY and wraps to bit 0](../images/op-rlc-iy-d.svg) |
| [`RL m`](rl-m) | ![RL m bit-flow diagram: operand m rotates left through CY](../images/op-rl-m.svg) |
| [`RRC m`](rrc-m) | ![RRC m bit-flow diagram: bit 0 of operand m rotates to CY and wraps to bit 7](../images/op-rrc-m.svg) |
| [`RR m`](rr-m) | ![RR m bit-flow diagram: operand m rotates right through CY](../images/op-rr-m.svg) |
| [`SLA m`](sla-m) | ![SLA m bit-flow diagram: 0 shifts into bit 0 of operand m and bit 7 shifts to CY](../images/op-sla-m.svg) |
| [`SRA m`](sra-m) | ![SRA m bit-flow diagram: bit 7 of operand m preserves sign while shifting right into bit 0 and CY](../images/op-sra-m.svg) |
| [`SRL m`](srl-m) | ![SRL m bit-flow diagram: 0 shifts into bit 7 of operand m and bit 0 shifts to CY](../images/op-srl-m.svg) |
| [`RLD`](rld) | ![RLD bit-flow diagram: BCD nibble rotate left between A(3..0) and (HL)](../images/op-rld.svg) |
| [`RRD`](rrd) | ![RRD bit-flow diagram: BCD nibble rotate right between A(3..0) and (HL)](../images/op-rrd.svg) |

## Bit Set, Reset, and Test

| Instruction | Operation |
| --- | --- |
| [`BIT b, r`](bit-b-r) | Z ← [rb]{.overline} |
| [`BIT b, (HL)`](bit-b-hl-ind) | Z ← (HL)b |
| [`BIT b, (IX+d)`](bit-b-ix-d) | Z ← ([IX+d]{.overline})b |
| [`BIT b, (IY+d)`](bit-b-iy-d) | Z ← ([IY+d]{.overline})b |
| [`SET b, r`](set-b-r) | rb ← 1 |
| [`SET b, (HL)`](set-b-hl-ind) | (HL)b ← 1 |
| [`SET b, (IX+d)`](set-b-ix-d) | (IX+d)b ← 1 |
| [`SET b, (IY+d)`](set-b-iy-d) | (IY + d) b ← 1 |
| [`RES b, m`](res-b-m) | sb ← 0 |

## Jump

| Instruction | Operation |
| --- | --- |
| [`JP nn`](jp-nn) | PC ← nn |
| [`JP cc, nn`](jp-cc-nn) | IF cc true, PC ← nn |
| [`JR e`](jr-e) | PC ← PC + e |
| [`JR C, e`](jr-c-e) | If C = 0, continue<br> |
| [`JR NC, e`](jr-nc-e) | If C = 1, continue<br> |
| [`JR Z, e`](jr-z-e) | If Z = 0, continue<br> |
| [`JR NZ, e`](jr-nz-e) | If Z = 1, continue<br> |
| [`JP (HL)`](jp-hl-ind) | PC ← HL |
| [`JP (IX)`](jp-ix-ind) | pc ← IX |
| [`JP (IY)`](jp-iy-ind) | PC ← IY |
| [`DJNZ, e`](djnz-e) | B ← B – 1<br> |

## Call and Return

| Instruction | Operation |
| --- | --- |
| [`CALL nn`](call-nn) | (SP – 1) ← PCH, (SP – 2) ← PCL, PC ← nn |
| [`CALL cc, nn`](call-cc-nn) | IF cc true: (sp – 1) ← PCH<br> |
| [`RET`](ret) | pCL ← (sp), pCH ← (sp+1) |
| [`RET cc`](ret-cc) | If cc true: PCL ← (sp), pCH ← (sp+1) |
| [`RETI`](reti) | Return from Interrupt |
| [`RETN`](retn) | Return from nonmaskable interrupt |
| [`RST p`](rst-p) | (SP – 1) ← PCH, (SP – 2) ← PCL, PCH ← 0, PCL ← P |

## Input and Output

| Instruction | Operation |
| --- | --- |
| [`IN A, (n)`](in-a-n-ind) | A ← (n) |
| [`IN r (C)`](in-r-c-ind) | r ← (C) |
| [`INI`](ini) | (HL) ← (C), B ← B – 1, HL ← HL + 1 |
| [`INIR`](inir) | (HL) ← (C), B ← B – 1, HL ← HL +1 |
| [`IND`](ind) | (HL) ← (C), B ← B – 1, HL ← HL – 1 |
| [`INDR`](indr) | (HL) ← (C), B ← 131, HL ← HL1 |
| [`OUT (n), A`](out-n-ind-a) | (n) ← A |
| [`OUT (C), r`](out-c-ind-r) | (C) ← r |
| [`OUTI`](outi) | (C) ← (HL), B ← B – 1, HL ← HL + 1 |
| [`OTIR`](otir) | (C) ← (HL), B ← B – 1, HL ← HL + 1 |
| [`OUTD`](outd) | (C) ← (HL), B ← B – 1, HL ← HL – 1 |
| [`OTDR`](otdr) | (C) ← (HL), B ← B – 1, HL ← HL – 1 |
