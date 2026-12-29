---
source: z80_cpu_user_manual.pdf
pdfPages: "79-84"
printedPages: "65-70"
section: Z80 Instruction Set
pageCoverage: "79 full; 80 full; 81 full; 82 full; 83 full; 84 full"
possibleTypos:
  - "The bit positions for each flag are listed in Table 21 and defined in (PDF 79; ends abruptly without 'Table 22.')"
  - "Table 22 (PDF 80): 'N | Add/Subtract' omits the word 'Flag' unlike the other flag rows"
  - "For the RLA, RRA, RLS, and RRS instructions (PDF 80; Z80 has no RLS/RRS instructions — likely meant RL and RR)"
  - "by the Compliment Carry Flag (CCF) instruction (PDF 80; misspelled 'Compliment' for 'Complement')"
  - "Decimal Adjust Accumulator Flag heading (PDF 81; repeats the Add/Subtract Flag N description verbatim under an inaccurate heading)"
  - "Addition example (PDF 81): horizontal divider rule appears only above 'SUM' instead of spanning across the operands"
  - "Operands of alike signs never cause overflow, as shown in the following example. (PDF 81; followed by +127 and –64, which have unlike signs)"
  - "otherwise the flag is set to1. (PDF 82; missing space in 'to1')"
  - "see Bit b, r in the Bit Set, Reset, and Test Group section on page 242 (PDF 82; instruction mnemonic is BIT b, r)"
  - "twos-complement vs twos complement (PDF 83; inconsistent hyphenation in the same paragraph)"
  - "The first cycle contains 4 clock periods/T states). (PDF 83; unmatched closing parenthesis)"
  - "the most-significant bit to the left and the least-significant bit to the right. (PDF 83; missing verb 'is')"
  - "PDF 84 list spacing inconsistencies: 'LD r,n' and 'LD I,A' omit space after comma unlike sibling entries"
---

# Z80 Instruction Set

This chapter provides a description of the assembly language instructions available with the Z80 CPU.

## Z80 Assembly Language

Assembly language allows the user to write a program without concern for memory addresses or machine instruction formats. It uses symbolic addresses to identify memory locations and mnemonic codes (op codes and operands) to represent the instructions. Labels (symbols) are assigned to a particular instruction step in a source program to identify that step as an entry point for use in subsequent instructions. Operands following each instruction represent storage locations, registers, or constant values. The assembly language also includes assembler directives that supplement the machine instruction. A pseudo-op, for example, is a statement that is not translated to a machine instruction, but rather is interpreted as a directive that controls the assembly process.

A program written in assembly language is called a *source program*, which consists of symbolic commands called *statements*. Each statement is written on a single line and can consist of one to four entries: A label field, an operation field, an operand field, and a comment field. The source program is processed by the assembler to obtain a machine language program (object program) that can be executed directly by the Z80 CPU.

Zilog provides several assemblers that differ in the features offered. Both absolute and relocatable assemblers are available with the Development and Micro-computer Systems. The absolute assembler is contained in base level software operating in a 16K memory space, while the relocating assembler is part of the RIO environment operating in a 32K memory space.

## Z80 Status Indicator Flags

The Flag registers, F and F', supply information to the user about the status of the Z80 CPU at any particular time. The bit positions for each flag are listed in Table 21 and defined in

| Bit | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Position** | S | Z | X | H | X | P/V | N | C |
[Table 21: Flag Register Bit Positions]


| Symbol | Field Name |
| --- | --- |
| C | Carry Flag |
| N | Add/Subtract |
| P/V | Parity/Overflow Flag |
| H | Half Carry Flag |
| Z | Zero Flag |
| S | Sign Flag |
| X | Not Used |
[Table 22: Flag Definitions]

Each of these two Flag registers contains 6 bits of status information that are set or cleared by CPU operations; bits 3 and 5 are not used. Four of these bits (C, P/V, Z, and S) can be tested for use with conditional JUMP, CALL, or RETURN instructions. The H and N flags cannot be tested; these two flags are used for BCD arithmetic.

### Carry Flag

The Carry Flag (C) is set or cleared depending on the operation being performed. For ADD instructions that generate a Carry, and for SUB instructions that generate a Borrow, the Carry Flag is set. The Carry Flag is reset by an ADD instruction that does not generate a Carry, and by a SUB instruction that does not generate a Borrow. This saved Carry facilitates software routines for extended precision arithmetic. Additionally, the DAA instruction sets the Carry Flag if the conditions for making the decimal adjustment are met.

For the RLA, RRA, RLS, and RRS instructions, the Carry bit is used as a link between the least-significant byte (LSB) and the most-significant byte (MSB) for any register or memory location. During the RLCA, RLC, and SLA instructions, the Carry flag contains the final value shifted out of bit 7 of any register or memory location. During the RRCA, RRC, SRA, and SRL instructions, the Carry flag contains the final value shifted out of bit 0 of any register or memory location.

For the logical instructions AND, OR, and XOR, the Carry flag is reset.

The Carry flag can also be set by the Set Carry Flag (SCF) instruction and complemented by the Compliment Carry Flag (CCF) instruction.

### Add/Subtract Flag

The Add/Subtract Flag (N) is used by the Decimal Adjust Accumulator instruction (DAA) to distinguish between the ADD and SUB instructions. For ADD instructions, N is cleared to 0. For SUB instructions, N is set to 1.

### Decimal Adjust Accumulator Flag

The Decimal Adjust Accumulator (DAA) instruction uses this flag to distinguish between ADD and SUBTRACT instructions. For all ADD instructions, N sets to 0. For all SUBTRACT instructions, N sets to 1.

### Parity/Overflow Flag

The Parity/Overflow (P/V) Flag is set to a specific state depending on the operation being performed. For arithmetic operations, this flag indicates an overflow condition when the result in the Accumulator is greater than the maximum possible number (+127) or is less than the minimum possible number (–128). This overflow condition is determined by examining the sign bits of the operands.

For addition, operands with different signs never cause overflow. When adding operands with similar signs and the result contains a different sign, the Overflow Flag is set, as shown in the following example.

```text
+120   =   0111   1000   ADDEND
+105   =   0110   1001   AUGEND
+225   =   1110   0001   (–95)   SUM
```

The two numbers added together result in a number that exceeds +127 and the two positive operands result in a negative number (–95), which is incorrect. The Overflow Flag is therefore set.

For subtraction, overflow can occur for operands of unalike signs. Operands of alike signs never cause overflow, as shown in the following example.

```text
     +127   0111   1111   MINUEND
(–)   –64   1100   0000   SUBTRAHEND
------------------------------------
     +191   1011   1111   DIFFERENCE
```

The minuend sign has changed from a positive to a negative, resulting in an incorrect difference; the Overflow Flag is set.

Another method for identifying an overflow is to observe the Carry to and out of the sign bit. If there is a Carry in and no Carry out, or if there is no Carry in and a Carry out, then an Overflow has occurred.

This flag is also used with logical operations and rotate instructions to indicate the resulting parity is even. The number of 1 bits in a byte are counted. If the total is Odd, ODD parity is flagged (i.e., P = 0). If the total is even, even parity is flagged (i.e., P = 1).

During the CPI, CPIR, CPD, and CPDR search instructions and the LDI, LDIR, LDD, and LDDR block transfer instructions, the P/V Flag monitors the state of the Byte Count (BC) Register. When decrementing, if the byte counter decrements to 0, the flag is cleared to 0; otherwise the flag is set to1.

During the LD *A*, *I* and LD *A, R* instructions, the P/V Flag is set with the value of the interrupt enable flip-flop (IFF2) for storage or testing.

When inputting a byte from an I/O device with an IN *r*, *(C)* instruction, the P/V Flag is adjusted to indicate data parity.

### Half Carry Flag

The Half Carry Flag (H) is set (1) or cleared (0) depending on the Carry and Borrow status between bits 3 and 4 of an 8-bit arithmetic operation. This flag is used by the Decimal Adjust Accumulator (DAA) instruction to correct the result of a packed BCD add or subtract operation. The H Flag is set (1) or cleared (0) as shown in Table 23.

| H Flag | Add | Subtract |
| --- | --- | --- |
| 1 | A Carry occurs from bit 3 to bit 4 | A Borrow from bit 4 occurs |
| 0 | No Carry occurs from bit 3 to bit 4 | No Borrow from bit 4 occurs |
[Table 23: Half Carry Flag Add/Subtract Operations]

### Zero Flag

The Zero Flag (Z) is set (1) or cleared (0) if the result generated by the execution of certain instructions is 0.

For 8-bit arithmetic and logical operations, the Z flag is set to a 1 if the resulting byte in the Accumulator is 0. If the byte is not 0, the Z flag is reset to 0.

For Compare (search) instructions, the Z flag is set to 1 if the value in the Accumulator is equal to the value in the memory location indicated by the value of the register pair HL.

When testing a bit in a register or memory location, the Z flag contains the complemented state of the indicated bit (see [`BIT b, r`](instructions/bit-b-r) in the [Bit Set, Reset, and Test Group](instructions/#bit-set-reset-and-test-group)).

When inputting or outputting a byte between a memory location and an INI, IND, OUTI, or OUTD I/O device, if the result of decrementing Register B is 0, then the Z flag is 1; otherwise, the Z flag is 0. Additionally, for byte inputs from I/O devices using IN *r*, *(C)*, the Z flag is set to indicate a 0-byte input.

### Sign Flag

The Sign Flag (S) stores the state of the most-significant bit of the Accumulator (bit 7). When the Z80 CPU performs arithmetic operations on signed numbers, the binary twos-complement notation is used to represent and process numeric information. A positive number is identified by a 0 in Bit 7. A negative number is identified by a 1. The binary equivalent of the magnitude of a positive number is stored in bits 0 to 6 for a total range of from 0 to 127. A negative number is represented by the twos complement of the equivalent positive number. The total range for negative numbers is from –1 to –128.

When inputting a byte from an I/O device to a register using an IN *r*, *(C)* instruction, the S Flag indicates either positive (S = 0) or negative (S = 1) data.

## Z80 Instruction Description

Execution time (E.T.) for each instruction is provided in microseconds for an assumed 4 MHz clock. Total machine cycles (M) are indicated with total clock periods, or *T states*. Also indicated are the number of T states for each M cycle, as shown in the following example.

| M Cycles | T States | E.T. |
| --- | --- | --- |
| 2 | 7(4,3) 4 MHz | 1.75 |

This example indicates that the instruction consists of two machine cycles. The first cycle contains 4 clock periods/T states). The second cycle contains 3 clock periods, for a total of 7 clock periods/T states. The instruction executes in 1.75 microseconds.

In the register format of each of the instructions that follow, the most-significant bit to the left and the least-significant bit to the right.

## 8-Bit Load Group

The following 8-bit load instructions are each described in this section. Simply click to jump to an instruction’s description to learn more.

- [`LD r, r'`](instructions/ld-r-r-prime)
- [`LD r, n`](instructions/ld-r-n)
- [`LD r, (HL)`](instructions/ld-r-hl-ind)
- [`LD r, (IX+d)`](instructions/ld-r-ix-d)
- [`LD r, (IY+d)`](instructions/ld-r-iy-d)
- [`LD (HL), r`](instructions/ld-hl-ind-r)
- [`LD (IX+d), r`](instructions/ld-ix-d-r)
- [`LD (IY+d), r`](instructions/ld-iy-d-r)
- [`LD (HL), n`](instructions/ld-hl-ind-n)
- [`LD (IX+d), n`](instructions/ld-ix-d-n)
- [`LD (IY+d), n`](instructions/ld-iy-d-n)
- [`LD A, (BC)`](instructions/ld-a-bc-ind)
- [`LD A, (DE)`](instructions/ld-a-de-ind)
- [`LD A, (nn)`](instructions/ld-a-nn-ind)
- [`LD (BC), A`](instructions/ld-bc-ind-a)
- [`LD (DE), A`](instructions/ld-de-ind-a)
- [`LD (nn), A`](instructions/ld-nn-ind-a)
- [`LD A, I`](instructions/ld-a-i)
- [`LD A, R`](instructions/ld-a-r)
- [`LD I, A`](instructions/ld-i-a)
- [`LD R, A`](instructions/ld-r-a)
