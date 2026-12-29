---
source: z80_cpu_user_manual.pdf
pdfPages: "53-61"
printedPages: "39-47"
section: Instruction Notation Summary; Instruction Op Codes; Load and Exchange
pageCoverage: "53 full; 54 full; 55 full; 56 full; 57 full; 58 full; 59 full; 60 full; 61 until Block Transfer and Search"
possibleTypos:
  - "Instructions in which the operand is implied contains no operand (PDF 54) — subject-verb mismatch"
  - "Table 6 (PDF 56): Source Register column 6 header reads F instead of H (opcodes 7C, 44, 4C, 54, 5C, 64, 6C, 74, DD 74 d, FD 74 d are for Register H)"
  - "Table 6 (PDF 56): Row (nn), column F (H) contains a stray period"
  - "8-, 18-, 24-, or 32-bit instructions (PDF 57) — should be 16-bit"
  - "LID E, (IX + 8) (PDF 57) — typo for LD E, (IX + 8)"
  - "LID A, (6F 32h) (PDF 57) — typo for LD A, (6F 32h)"
  - "Figure 35 (PDF 58): Includes stray label 'One or Two Bytes' and omits closing parenthesis after 'Two’s Complement'"
  - "Table 7 (PDF 59): Row AF, column (SP) reads P1 instead of F1"
  - "Table 7 (PDF 59): Row (SP) PUSH opcodes read F6, C6, D6, E6, DD E6, FD E6 instead of F5, C5, D5, E5, DD E5, FD E5"
  - "Table 7 (PDF 59): Left margin contains a stray period below Register Indirect"
  - "The PUSH and POP instruction adjust the SP after every execution (PDF 59) — singular 'instruction' with plural verb 'adjust'"
  - "Figure 37 (PDF 61): Shows E6 / 07 and caption 'Example of a 2-Byte Load Indexed/Immediate Instruction Sequence' instead of the 3-byte LD DE, 0659h sequence (11 / 59 / 06) introduced on PDF 60"
  - "Table 8 (PDF 61): DE is listed twice under Implied Addressing (rows 3 and 5); row 3 holds opcode D9 (EXX)"
---

### Instruction Notation Summary

Table 4 lists the operand notations and descriptions used in the Z80 Instruction Set.

| Notation | Description |
| --- | --- |
| ***r*** | Identifies any of the registers **A, B, C, D, E, H,** or **L** |
| ***(HL)*** | Identifies the contents of the memory location, whose address is specified by the contents of the register pair **HL** |
| ***(IX+d)*** | Identifies the contents of the memory location, whose address is specified by the contents of the *Index* register pair **IX** plus the signed displacement ***d*** |
| ***(IY+d)*** | Identifies the contents of the memory location, whose address is specified by the contents of the *Index* register pair **IY** plus the signed displacement ***d*** |
| ***n*** | Identifies a one-byte unsigned integer expression in the range (**0 to 255**) |
| ***nn*** | Identifies a two-byte unsigned integer expression in the range (**0 to 65535**) |
| ***d*** | Identifies a one-byte signed integer expression in the range (**-128 to +127**) |
| ***b*** | Identifies a one-bit expression in the range (**0 to 7**). The most-significant bit to the left is bit 7 and the least-significant bit to the right is bit 0 |
| ***e*** | Identifies a one-byte signed integer expression in the range (**-126 to +129**) for *relative* jump offset from current location |
| **cc** | Identifies the status of the *Flag Register* as any of (**NZ, Z, NC, C, PO, PE, P,** or **M**) for the conditional jumps, calls, and return instructions |
| ***qq*** | Identifies any of the register pairs **BC, DE, HL** or **AF** |
| ***ss*** | Identifies any of the register pairs **BC, DE, HL** or **SP** |
| ***pp*** | Identifies any of the register pairs **BC, DE, IX** or **SP** |
| ***rr*** | Identifies any of the register pairs **BC, DE, IY** or **SP** |
| ***s*** | Identifies any of ***r, n, (HL), (IX+d)*** or ***(IY+d)*** |
| ***m*** | Identifies any of ***r, (HL), (IX+d)*** or ***(IY+d)*** |
[Table 4. Instruction Notation Summary]

### Instruction Op Codes

This section describes each of the Z80 instructions and provides tables listing the op codes for every instruction. In each of these tables, the op codes in shaded areas are identical to those offered in the 8080A CPU. Also depicted is the assembly language mnemonic that is used for each instruction. All instruction op codes are listed in hexadecimal notation. Single-byte op codes require two hex characters while double byte op codes require four hex characters. For convenience, the conversion from hex to binary is repeated in Table 5.

| Hex | | Binary | | Decimal |
| :---: | :---: | :---: | :---: | :---: |
| 0 | = | 0000 | = | 0 |
| 1 | = | 0001 | = | 1 |
| 2 | = | 0010 | = | 2 |
| 3 | = | 0011 | = | 3 |
| 4 | = | 0100 | = | 4 |
| 5 | = | 0101 | = | 5 |
| 6 | = | 0110 | = | 6 |
| 7 | = | 0111 | = | 7 |
| 8 | = | 1000 | = | 8 |
| 9 | = | 1001 | = | 9 |
| A | = | 1010 | = | 10 |
| B | = | 1011 | = | 11 |
| C | = | 1100 | = | 12 |
| D | = | 1101 | = | 13 |
| E | = | 1110 | = | 14 |
| F | = | 1111 | = | 15 |
[Table 5. Hex, Binary, Decimal Conversion Table]

The Z80 instruction mnemonics consist of an op code and zero, one, or two operands. Instructions in which the operand is implied contains no operand. Instructions that contain only one logical operand, in which one operand is invariant (such as the Logical OR instruction), are represented by a one-operand mnemonic. Instructions that contain two varying operands are represented by two operand mnemonics.

#### Load and Exchange

Table 6 defines the op codes for all of the 8-bit load instructions implemented in the Z80 CPU. Also described in this table is the type of addressing used for each instruction. The source of the data is found on the top horizontal row and the destination is specified in the left column. For example, load Register C from Register B uses the op code `48h`. In all of the figures, the op code is specified in hexadecimal notation and the `48h` (`0100 1000` binary) code is fetched by the CPU from external memory during M1 time, decoded, and then the register transfer is automatically performed by the CPU.

The assembly language mnemonic for this entire group is LD, followed by the destination, followed by the source (LD DEST, SOURCE).

::: info Note:
Several combinations of addressing modes are possible. For example, the source can use register addressing and the destination can be registered indirect; such as load the memory location pointed to by Register HL with the contents of the D Register. The op code for this operation is 72. The mnemonic for this load instruction is LD *(HL), D*.
:::

| || Source ||||||||||||||||
| || Implied || Register ||||||| Reg Indirect ||| Indexed || Ext. | Imm. |
| **Destination** || **I** | **R** | **A** | **B** | **C** | **D** | **E** | **F** | **L** | **(HL)** | **(BC)** | **(DE)** | **(IX+d)** | **(IY+d)** | **(nn)** | **n** |
| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Register | A | ED<br>57 | ED<br>5F | 7F | 78 | 79 | 7A | 7B | 7C | 7D | 7E | 0A | 1A | DD<br>7E<br>d | FD<br>7E<br>d | 3A<br>nn | 3E<br>n |
| | B | | | 47 | 40 | 41 | 42 | 43 | 44 | 45 | 46 | | | DD<br>46<br>d | FD<br>46<br>d | | 06<br>n |
| | C | | | 4F | 48 | 49 | 4A | 4B | 4C | 4D | 4E | | | DD<br>4E<br>d | FD<br>4E<br>d | | 0E<br>n |
| | D | | | 57 | 50 | 51 | 52 | 53 | 54 | 55 | 56 | | | DD<br>56<br>d | FD<br>56<br>d | | 16<br>n |
| | E | | | 5F | 58 | 59 | 5A | 5B | 5C | 5D | 5E | | | DD<br>5E<br>d | FD<br>5E<br>d | | 1E<br>n |
| | H | | | 67 | 60 | 61 | 62 | 63 | 64 | 65 | 66 | | | DD<br>66<br>d | FD<br>66<br>d | | 26<br>n |
| | L | | | 6F | 68 | 69 | 6A | 6B | 6C | 6D | 6E | | | DD<br>6E<br>d | FD<br>6E<br>d | | 2E<br>n |
| Register Indirect | (HL) | | | 77 | 70 | 71 | 72 | 73 | 74 | 75 | | | | | | | 36<br>n |
| | (BC) | | | 02 | | | | | | | | | | | | | |
| | (DE) | | | 12 | | | | | | | | | | | | | |
| Indexed | (IX+d) | | | DD<br>77<br>d | DD<br>70<br>d | DD<br>71<br>d | DD<br>72<br>d | DD<br>73<br>d | DD<br>74<br>d | DD<br>75<br>d | | | | | | | DD<br>36<br>d<br>n |
| | (IY+d) | | | FD<br>77<br>d | FD<br>70<br>d | FD<br>71<br>d | FD<br>72<br>d | FD<br>73<br>d | FD<br>74<br>d | FD<br>75<br>d | | | | | | | FD<br>36<br>d<br>n |
| Ext. Addr. | (nn) | | | 32<br>n<br>n | | | | | . | | | | | | | | |
| Implied | I | | | ED<br>47 | | | | | | | | | | | | | |
| | R | | | ED<br>4F | | | | | | | | | | | | | |
[Table 6. 8-Bit Load Group LD]

::: info Note:
See the [8-Bit Load Group](instructions/#_8-bit-load-group) instruction cards.
:::

The parentheses around the HL indicate that the contents of HL are used as a pointer to a memory location. In all Z80 load instruction mnemonics, the destination is always listed first, with the source following. The Z80 assembly language is defined for ease of programming. Every instruction is self documenting and programs written in Z80 language are easy to maintain.

In Table 6, some op codes that are available in the Z80 CPU use two bytes. This feature is an efficient method of memory utilization because 8-, 18-, 24-, or 32-bit instructions are implemented in the Z80 CPU. Often utilized instructions such as arithmetic or logical operations are only eight bits, which results in better memory utilization than is achieved with fixed instruction sizes such as 16 bits.

All load instructions using indexed addressing for either the source or destination location actually use three bytes of memory, with the third byte being the displacement, *d*. For example, a Load Register E instruction with the operand pointed to by IX with an offset of +8 is written as:

```asm
LID E, (IX + 8)
```

The instruction sequence for this value in memory is shown in Figure 32.

![Example of a 3-Byte Load Indexed Instruction Sequence showing Address A DD, A+1 5E, A+2 08](images/fig-32.svg)

Figure 32. Example of a 3-Byte Load Indexed Instruction Sequence {.caption}

The two extended addressing instructions are also three-byte instructions. For example, the instruction to load the Accumulator with the operand in memory location `6F32h` is written as:

```asm
LID A, (6F 32h)
```

The instruction sequence for this value in memory is shown in Figure 33.

![Example of a 3-Byte Load Extended Instruction Sequence showing Address A 3A, A+1 32, A+2 6F](images/fig-33.svg)

Figure 33. Example of a 3-Byte Load Extended Instruction Sequence {.caption}

In this figure, note that the low-order portion of the address is always the first operand.

The load immediate instructions for the general-purpose 8-bit registers are two-byte instructions. The instruction for loading Register H with the value `36h` is written as:

```asm
LD H, 36h
```

The instruction sequence for this value in memory is shown in Figure 34.

![Example of a 2-Byte Load Immediate Instruction Sequence showing Address A 26, A+1 36](images/fig-34.svg)

Figure 34. Example of a 2-Byte Load Immediate Instruction Sequence {.caption}

Loading a memory location using indexed addressing for the destination and immediate addressing for the source requires four bytes. For example:

```asm
LD (IX–15), 21h
```

The instruction sequence for this value in memory is shown in Figure 35.

![Example of a 4-Byte Load Indexed/Immediate Instruction Sequence showing Address A DD, A+1 36, A+2 F1, A+3 21](images/fig-35.svg)

Figure 35. Example of a 4-Byte Load Indexed/Immediate Instruction Sequence {.caption}

In this figure, note that with any indexed addressing, the displacement always follows directly after the op code.

Table 7 specifies the 16-bit load operations, for which the extended addressing feature covers all register pairs. Register indirect operations specifying the stack pointer are the PUSH and POP instructions. The mnemonic for these instructions is PUSH and POP.

| || Source ||||||||||
| || Register ||||||| Imm. Ext. | Ext. | Reg. Indir. |
| **Register** || **AF** | **BC** | **DE** | **HL** | **SP** | **IX** | **IY** | **nn** | **(nn)** | **(SP)** |
| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| | AF | | | | | | | | | | P1 |
| | BC | | | | | | | | 01<br>n<br>n | ED<br>4B<br>n<br>n | C1 |
| | DE | | | | | | | | 11<br>n<br>n | ED<br>5B<br>n<br>n | D1 |
| | HL | | | | | | | | 21<br>n<br>n | 2A<br>n<br>n | E1 |
| | SP | | | | F9 | | DD<br>F9 | FD<br>F9 | 31<br>n<br>n | ED<br>7B<br>n<br>n | |
| | IX | | | | | | | | DD<br>21<br>n<br>n | DD<br>2A<br>n<br>n | DD<br>E1 |
| | IY | | | | | | | | FD<br>21<br>n<br>n | FD<br>2A<br>n<br>n | FD<br>E1 |
| Extended | (nn) | | ED<br>43<br>n<br>n | ED<br>53<br>n<br>n | 22<br>n<br>n | ED<br>73<br>n<br>n | DD<br>22<br>n<br>n | FD<br>22<br>n<br>n | | | |
| PUSH Instructions → Register Indirect | (SP) | F6 | C6 | D6 | E6 | | DD<br>E6 | FD<br>E6 | | | |
| . | | | | | | | | | | | POP Instructions |
[Table 7. 16-Bit Load Group LD, PUSH, and POP]

Note: The PUSH and POP instruction adjust the SP after every execution.

::: info Note:
See the [16-Bit Load Group](instructions/#_16-bit-load-group) instruction cards.
:::

These 16-bit load operations differ from other 16-bit loads in that the stack pointer is automatically decremented and incremented as each byte is pushed onto or popped from the stack, respectively. For example, the PUSH AF instruction is a single-byte instruction with the op code of `F5h`. During execution, this sequence is generated as:

```text
Decrement SP
LD (SP), A
Decrement SP
LD (SP), F
```

The external stack now appears as shown in Figure 36.

![Example of a 16-Bit Load Operation showing stack (SP) F Top of stack and (SP+1) A](images/fig-36.svg)

Figure 36. Example of a 16-Bit Load Operation {.caption}

The POP instruction is the exact reverse of a PUSH. All PUSH and POP instructions utilize a 16-bit operand and the high-order byte is always pushed first and popped last.

```text
PUSH BC is PUSH B then C
PUSH DE is PUSH D then E
PUSH HL is PUSH H then L
POP HL is POP L then H
```

The instruction using extended immediate addressing for the source requires two bytes of data following the op code, as shown in the following example:

```asm
LD DE, 0659h
```

The instruction sequence for this value in memory is shown in Figure 37.

![Example of a 2-Byte Load Indexed/Immediate Instruction Sequence showing Address A E6 Op Code, A+1 07 Operand](images/fig-37.svg)

Figure 37. Example of a 2-Byte Load Indexed/Immediate Instruction Sequence {.caption}

In all extended immediate or extended addressing modes, the low-order byte always appears first after the op code.

Table 8 lists the 16-bit exchange instructions implemented in the Z80 CPU. Op code `08h` allows the programmer to switch between the two pairs of Accumulator flag registers, while `D9h` allows the programmer to switch between the duplicate set of six general-purpose registers. These op codes are only one byte in length to minimize the time necessary to perform the exchange so that the duplicate banks can be used to make fast interrupt response times.

| || Implied Addressing |||||
| || **AF'** | **BC', DE', and HL'** | **HL** | **IX** | **IY** |
| --- | --- | :---: | :---: | :---: | :---: | :---: |
| Implied | AF | 08 | | | | |
| | BC | | | | | |
| | DE | | D9 | | | |
| | HL | | | | | |
| | DE | | | EB | | |
| Register Indirect | (SP) | | | E3 | DD<br>E3 | FD<br>E3 |
[Table 8. Exchanges EX and EXX]
