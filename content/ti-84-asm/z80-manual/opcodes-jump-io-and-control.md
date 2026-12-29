---
source: z80_cpu_user_manual.pdf
pdfPages: "72-78"
printedPages: "58-64"
section: "Jump, Call, and Return; Input/Output; CPU Control Group"
pageCoverage: "72 from Jump, Call, and Return; 73 full; 74 full; 75 full; 76 full; 77 full; 78 full"
possibleTypos:
  - "Table 15 (PDF 73): Column header reads 'Reg B¹0' (superscript 1 artifact for 'Reg B≠0')"
  - "Table 15 (PDF 73): JUMP JP IMMED. EXT. Carry opcode printed as 'D8' (actual Z80 opcode for JP C, nn is DA; D8 is RET C)"
  - "Table 15 (PDF 73): JUMP JP Register INDIR. (HL) Un-Cond. opcode printed as 'EB' (actual Z80 opcode for JP (HL) is E9; EB is EX DE, HL)"
  - "Table 15 (PDF 73): Return mnemonic printed as 'RE' (missing 'T'; should be 'RET')"
  - "PDF 74 prose: 'Two special return instruction are included' (missing 's' in 'instructions')"
  - "PDF 74 prose: 'normal return from nested interrupt.' (singular 'interrupt')"
  - "Table 16 (PDF 74): Inconsistent spacing in 'N+10,N+11', 'N + 12', and 'DJNZ – 8' (en-dash with spaces)"
  - "PDF 75 prose (Input/Output): 'In the IN A and OUT n, A instructions' (missing ', (n)' in 'IN A, (n)')"
  - "Table 18 (PDF 76): Column header printed as 'Register Indirect) (c)' (stray closing parenthesis and lowercase 'c')"
  - "Table 18 (PDF 76): IN A, (C) opcode printed as 'ED 7B' (actual Z80 opcode is ED 78; ED 7B is LD SP, (nn))"
  - "Table 18 (PDF 76): INIR printed as 'INIR: INP, Inc HL, Dec B, repeat if B≠0' ('INP' typo for 'input'; inconsistent 'Inc' capitalization)"
  - "Table 18 (PDF 76): IND printed as 'IND: input & Inc Dec HL, Dec B' (stray 'Inc' before 'Dec HL')"
  - "Table 19 (PDF 77): Caption printed as 'Table 19. 8-Bit Arithmetic and Logic' (copy-paste error in source PDF; this is the Output Group table)"
  - "Table 19 (PDF 77): All five left-column labels have a stray '11' prefix ('11OUT', '11OUT: output inc HL, dec B', '11OUT: output dec B, repeat if B≠0', '11OUT: output dec HL and B', '11OUTDR: output, dec HL and B, repeat if B≠0'); block output mnemonics should be OUTI, OTIR, OUTD, OTDR"
  - "Table 19 (PDF 77): Right-side label reads 'Block Output Command' (singular) vs 'Block Input Commands' (plural) in Table 18"
  - "PDF 77 prose (CPU Control Group): 'Table 20 shows the six general-purpose CPU control instructions.' (Table 20 actually lists 7 rows: NOP, HALT, DI, EI, IM0, IM1, IM2)"
  - "Table 20 (PDF 78): 'Disable INT (EI)' (parenthetical mnemonic should be 'DI', though opcode F3 is correct)"
  - "Table 20 (PDF 78): 'Indirect call using Register I and B bits from INTER device as a pointer' ('B bits' OCR/typo for '8 bits'; 'INTER' for interrupting)"
---

### Jump, Call, and Return

Table 15 lists all of the jump, call, and return instructions implemented in the Z80 CPU. A jump is a branch in a program in which the program counter is loaded with a 16-bit value as specified by one of the three available addressing modes (Immediate Extended, Relative, or Register Indirect). In Table 15, the jump group includes several conditions that can be specified before the jump is made. If these conditions are not met, the program merely continues with the next sequential instruction. The conditions are all dependent on the data in the Flag Register. The immediate extended addressing is used to jump to any location in the memory. This instruction requires three bytes (i.e., two bytes designated to specifying the 16-bit address), with the low-order address byte first, followed by the high-order address byte.

An example of an unconditional jump to memory location `3E32h` is shown in Figure 40.

![Unconditional jump sequence diagram showing Address A containing C3 (Op Code), A+1 containing 32 (low-order Address), and A+2 containing 3E (high-order Address)](images/fig-40.svg)

Figure 40. Example of an Unconditional Jump Sequence {.caption}

The Relative Jump instruction uses only two bytes, the second byte is a signed two’s complement displacement from the existing Program Counter. This displacement can be in the range of +129 to –126 and is measured from the address of the instruction op code.

| | | | Condition ||||||||||
| | | | **Un-Cond.** | **Carry** | **Non-Carry** | **Zero** | **Non-Zero** | **Parity Even** | **Parity Odd** | **Sign Neg** | **Sign Pos** | **Reg B¹0** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| JUMP JP | IMMED. EXT. | nn | C3<br>n<br>n | D8<br>n<br>n | D2<br>n<br>n | CA<br>n<br>n | C2<br>n<br>n | EA<br>n<br>n | E2<br>n<br>n | FA<br>n<br>n | F2<br>n<br>n | |
| JUMP JR | RELATIVE | PC+e | 18<br>e–2 | 38<br>e–2 | 30<br>e–2 | 28<br>e–2 | 20<br>e–2 | | | | | |
| JUMP JP | Register INDIR. | (HL) | EB | | | | | | | | | |
| | | (IX) | DD<br>E9 | | | | | | | | | |
| | | (IY) | FD<br>E9 | | | | | | | | | |
| CALL | IMMED. EXT. | nn | CD<br>n<br>n | DC<br>n<br>n | D4<br>n<br>n | CC<br>n<br>n | C4<br>n<br>n | EC<br>n<br>n | E4<br>n<br>n | FC<br>n<br>n | F4<br>n<br>n | |
| Decrement B, Jump If Non-Zero DJNZ | RELATIVE | PC+e | | | | | | | | | | 10<br>e–2 |
| Return RE | REGISTER INDIR. | (SP)<br>(SP+1) | C9 | D8 | D0 | C8 | C0 | E8 | E0 | F8 | F0 | |
| Return From Interrupt RETI | | | ED<br>4D | | | | | | | | | |
| Return From Non-Maskable Interrupt RETN | | | ED<br>45 | | | | | | | | | |
[Table 15. Jump, Call, and Return Group]

::: info Note:
See the [Jump Group](instructions/#jump-group) instruction cards.
:::

Three types of Register Indirect jumps are also included. These instructions are implemented by loading the register pair HL or one of the index registers IX or IY directly into the Program Counter. This feature allows for program jumps to be a function of previous calculations.

A Call is a special form of a jump in which the address of the byte following the call instruction is pushed onto the stack before the jump is made. A return instruction is the reverse of a call because the data on the top of the stack is popped directly into the Program Counter to form a jump address. The call and return instructions allow for simple subroutine and interrupt handling. Two special return instruction are included in the Z80 family of microprocessors. The return from interrupt instruction (`RETI`) and the return from nonmaskable interrupt (`RETN`) are treated in the CPU as an unconditional return identical to the op code `C9h`. The difference is that (`RETI`) can be used at the end of an interrupt routine and all Z80 peripheral chips recognize the execution of this instruction for proper control of nested priority interrupt handling. This instruction, coupled with the Z80 CPU’s peripheral devices implementation, simplifies the normal return from nested interrupt. Without this feature, the following software sequence is necessary to inform the interrupting device that the interrupt routine is completed:

```asm
Disable Interrupt  ; Prevent interrupt before routine is exited.
LD A, n            ; Notify peripheral that service routine
                   ; is complete.
OUT n, A
Enable Interrupt
Return
```

This seven-byte sequence can be replaced with the one-byte `EI` instruction and the two-byte `RETI` instruction in the Z80 CPU. This instruction is important because interrupt service time often must be minimized.

The `DJNZ` instruction is used to facilitate program loop control. This two-byte relative jump instruction decrements Register B, and the jump occurs if Register B is not decremented to 0. The relative displacement is expressed as a signed two’s complement number. A simple example of its use is shown in Table 16.

| Address | Instruction | Comments |
| --- | --- | --- |
| N, N+1 | LD B, 7 | ; Set B Register to count of 7 |
| N+2 to N+9 | (Perform a sequence of instructions) | ; Loop to be performed 7 times |
| N+10,N+11 | DJNZ – 8 | ; To jump from N+12 to N+2 |
| N + 12 | (Next instruction) | |
[Table 16. Example Usage of the DJNZ Instruction]

Table 17 lists the eight op codes for the Restart instruction, which is a single-byte call to any of the eight addresses listed. A simple mnemonic for each of these eight calls is also listed. The Restart instruction is useful for frequently-used routines due to its minimal memory consumption.

| | | Op Code | |
| --- | --- | --- | --- |
| CALL Address | 0000h | C7 | RST 0 |
| | 0008h | CF | RST 8 |
| | 0010h | D7 | RST 16 |
| | 0018h | DF | RST 24 |
| | 0020h | E7 | RST 32 |
| | 0028h | EF | RST 40 |
| | 0030h | F7 | RST 48 |
| | 0038h | FF | RST 56 |
[Table 17. Restart Group]

::: info Note:
See the [Call and Return Group](instructions/#call-and-return-group) instruction cards.
:::

### Input/Output

The Z80 CPU contains an extensive set of input and output instructions, as shown in Tables 18 and 19. The addressing of the input or output device can be either absolute or Register Indirect, using the C register. In the Register Indirect addressing mode, data can be transferred between the I/O devices and any of the internal registers. In addition, eight block transfer instructions are implemented. These instructions are similar to the memory block transfers except that they use register pair HL for a pointer to the memory source (output commands) or destination (input commands) while Register B is used as a byte counter. Register C holds the address of the port for which the input or output command is required. Because Register B is eight bits in length, the I/O block transfer command handles up to 256 bytes.

In the `IN A` and `OUT n, A` instructions, the I/O device’s *n* address appears in the lower half of the address bus (A7–A0), while the Accumulator content is transferred in the upper half of the address bus. In all Register Indirect input output instructions, including block I/O transfers, the contents of the C Register are transferred to the lower half of the address bus (device address) while the contents of Register B are transferred to the upper half of the address bus.

| | | | | **Immediate (n)** | **Register Indirect) (c)** | |
| --- | --- | --- | --- | --- | --- | --- |
| Input Destination | Input IN | Register Address | A | DB<br>n | ED<br>7B | |
| | | | B | | ED<br>40 | |
| | | | C | | ED<br>48 | |
| | | | D | | ED<br>50 | |
| | | | E | | ED<br>58 | |
| | | | H | | ED<br>60 | |
| | | | L | | ED<br>68 | |
| | INI: input & inc HL, Dec B | Register Indir | (HL) | | ED<br>A2 | Block Input Commands |
| | INIR: INP, Inc HL, Dec B, repeat if B≠0 | | | | ED<br>B2 | |
| | IND: input & Inc Dec HL, Dec B | | | | ED<br>AA | |
| | INDR: input, Dec HL, Dec B, repeat if B≠0 | | | | ED<br>BA | |
[Table 18. Input Group]


| | | | Source |||||||| |
| | | | **Register** ||||||| **Register Indirect** | |
| | | | **A** | **B** | **C** | **D** | **E** | **H** | **L** | **(HL)** | |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 11OUT | Immediate | (n) | D3<br>n | | | | | | | | |
| | Register Indirect | (c) | ED<br>79 | ED<br>41 | ED<br>49 | ED<br>51 | ED<br>59 | ED<br>61 | ED<br>69 | | |
| 11OUT: output inc HL, dec B | | | | | | | | | | ED<br>A3 | Block Output Command |
| 11OUT: output dec B, repeat if B≠0 | | | | | | | | | | ED<br>B3 | |
| 11OUT: output dec HL and B | | | | | | | | | | ED<br>AB | |
| 11OUTDR: output, dec HL and B, repeat if B≠0 | | | | | | | | | | ED<br>BB | |
| | Port Destination Address | | | | | | | | | | |
[Table 19. 8-Bit Arithmetic and Logic]

::: info Note:
See the [Input and Output Group](instructions/#input-and-output-group) instruction cards.
:::

### CPU Control Group

Table 20 shows the six general-purpose CPU control instructions. The `HALT` instruction suspends CPU operation until a subsequent interrupt is received, while the `DI` and `EI` are used to lock out and enable interrupts. The three interrupt mode commands set the CPU to any of the three available interrupt response modes; each of these is described in the next paragraph. The `NOP` instruction has no function.

| Instruction | Op Code | Description |
| --- | --- | --- |
| NOP | 00 | |
| HALT | 76 | |
| Disable INT (EI) | F3 | |
| Enable INT (EI) | FB | |
| Set INT Mode 0 IM0 | ED<br>46 | 8080A mode |
| Set INT Mode 1 IM1 | ED<br>56 | Call to address 0038h |
| Set INT Mode 2 IM2 | ED<br>5E | Indirect call using Register I and B bits from INTER device as a pointer |
[Table 20. Miscellaneous CPU Control]

If Mode 0 is set, the interrupting device can insert any instruction on the data bus and allow the CPU to execute it. Mode 1 is a simplified mode in which the CPU automatically executes a restart (`RST`) at address `0038h` so that no external hardware is required (the old Program Counter content is pushed onto the stack). Mode 2 is the most powerful because it allows for an indirect call to any location in memory. With this mode, the CPU forms a 16-bit memory address in which the upper eight bits are the contents of Register I, and the lower eight bits are supplied by the interrupting device. This address points to the first of two sequential bytes in a table in which the address of the service routine is located, as shown in Figure 41. The CPU automatically obtains the starting address and performs a `CALL` instruction to this address.

![Mode 2 interrupt command diagram showing a two-byte interrupt table entry labeled Address of Interrupt Service Routine, with an arrow pointing to the first byte labeled Pointer to Interrupt Table, Register I is Upper Address, Peripheral Supplies Lower Address](images/fig-41.svg)

Figure 41. Mode 2 Interrupt Command {.caption}
