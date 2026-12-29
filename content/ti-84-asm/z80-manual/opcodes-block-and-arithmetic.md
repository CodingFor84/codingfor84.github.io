---
source: z80_cpu_user_manual.pdf
pdfPages: "61-66"
printedPages: "47-52"
section: Block Transfer and Search; Arithmetic and Logical
pageCoverage: "61 from Block Transfer and Search; 62 full; 63 full; 64 full; 65 full; 66 full"
possibleTypos:
  - "Table 9 (PDF 62): All four transfer descriptions write (DE) → (HL) with reversed direction arrow (should be (HL) → (DE))"
  - "Table 9 (PDF 62): LDIR, – includes a stray comma after LDIR"
  - "Table 9 (PDF 62): LDD writes Inc HL and DE, Dec BC (should be Dec HL and DE, Dec BC)"
  - "PDF 62 prose: (1KB = 1024 bits) (should be 1024 bytes)"
  - "Table 10 (PDF 63): CPRI. Inc HL, Dec BC / Repeat until) BC = 0 or find match (should be CPIR, no period, no stray closing parenthesis)"
  - "Table 10 (PDF 63): WD Dec HL and BC (OCR artifact for CPD)"
  - "PDF 63 prose: CPl (lowercase l instead of capital I in CPI)"
  - "Table 11 (PDF 64): Column header F (should be H)"
  - "Table 11 (PDF 64): Column header (lY+d) (lowercase l instead of capital I in IY)"
  - "Table 11 (PDF 64): ADD (HL) opcode is printed as 88 (should be 86)"
  - "PDF 64 prose: All of these operations effect the Flag Register (should be affect)"
  - "Table 12 (PDF 65): (two’s complement is missing its closing parenthesis"
  - "PDF 66 prose: Table 12 lists all of the 16-bit arithmetic operations (should be Table 13; PDF hyperlink also points to Table 12)"
  - "Table 13 (PDF 66): DEC BC opcode is printed as DB (should be 0B)"
---

### Block Transfer and Search

Table 9 lists the extremely powerful block transfer instructions. These instructions operate with three registers.

- HL points to the source location
- DE points to the destination location
- BC is a byte counter

| Destination || Source ||
| --- | --- | --- | --- |
| Register Indirect | (DE) | Register Indirect | |
| | | (HL) | |
| | | (ED)<br>A0 | LDI – Load (DE) → (HL)<br>Inc HL and DE, Dec BC |
| | | (ED)<br>B0 | LDIR, – Load (DE) → (HL)<br>Inc HL and DE, Dec BC; repeat until BC = 0. |
| | | (ED)<br>A8 | LDD – Load (DE) → (HL)<br>Inc HL and DE, Dec BC |
| | | (ED)<br>B8 | LDDR – Load (DE) → (HL)<br>Dec HL and DE, Dec BC; repeat until BC = 0. |
| Note: Register HL points to the source; the DE Register points to the destination; the BC Register is a byte counter. ||||
[Table 9. Block Transfer Group]

After the programmer initializes these three registers, any of these four instructions can be used. The Load and Increment (LDI) instruction moves one byte from the location pointed to by HL to the location pointed to by DE. Register pairs HL and DE are then automatically incremented and are ready to point to the following locations. The byte counter (i.e., register pair BC) is also decremented at this time. This instruction is valuable when the blocks of data must be moved but other types of processing are required between each move. The Load, Increment and Repeat (LDIR) instruction is an extension of the LDI instruction. The same load and increment operation is repeated until the byte counter reaches the count of zero. As a result, this single instruction can move any block of data from one location to any other.

Because 16-bit registers are used, the size of the block can be up to 64 KB long (1KB = 1024 bits) and can be moved from any location in memory to any other location. Furthermore, the blocks can be overlapping because there are no constraints on the data used in the three register pairs.

The LDD and LDDR instructions are similar to LDI and LDIR. The only difference is that register pairs HL and DE are decremented after every move so that a block transfer starts from the highest address of the designated block rather than the lowest.

Table 10 specifies the op codes for the four block search instructions. The first, CPI (Compare and Increment) compares the data in the Accumulator with the contents of the memory location pointed to by Register HL. The result of the compare is stored in one of the flag bits and the HL register pair is then incremented and the byte counter (register pair BC) is decremented.

| Search Location | |
| --- | --- |
| Register Indirect | |
| (HL) | |
| (ED)<br>A1 | CPI<br>Inc HL, Dec BC |
| (ED)<br>B1 | CPRI. Inc HL, Dec BC<br>Repeat until) BC = 0 or find match |
| (ED)<br>A9 | WD Dec HL and BC |
| (ED)<br>B9 | CPDR Dec HL and BC<br>Repeat until BC = 0 or find match |
| Note: HL points to a location in memory to be compared with Accumulator contents; BC is a byte counter. ||
[Table 10. Block Search Group]

::: info Note:
See the [Exchange, Block Transfer, and Search Group](instructions/#exchange-block-transfer-and-search-group) instruction cards.
:::

The CPIR instruction is merely an extension of the CPl instruction in which the compare is repeated until either a match is found or the byte counter (register pair BC) becomes zero. As a result, this single instruction can search the entire memory for any 8-bit character.

The Compare and Decrement (CPD) and Compare, Decrement, and Repeat (CPDR) instructions are similar; however, their only difference is that they decrement HL after every compare so that they search the memory in the opposite direction; i.e., the search is started at the highest location in the memory block.

These block transfer and compare instructions are extremely powerful in string manipulation applications.

### Arithmetic and Logical

Table 11 lists all of the 8-bit arithmetic operations that can be performed with the Accumulator. Also listed are the increment (INC) and decrement (DEC) instructions. In all of these instructions, with the exception of INC and DEC, the specified 8-bit operation is performed between the data in the Accumulator and the source data.

| | Source |||||||||||
| | Register Addressing ||||||| Register Indirect | Indexed || Immediate |
| Destination | A | B | C | D | E | F | L | (HL) | (IX+d) | (lY+d) | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ADD | 87 | 80 | 81 | 82 | 83 | 84 | 85 | 88 | DD<br>86<br>d | FD<br>86<br>d | C6<br>n |
| Add with Carry<br>ADC | 8F | 88 | 89 | 8A | 8B | 8C | 8D | 8E | DD<br>8E<br>d | FD<br>8E<br>d | CE<br>n |
| Subtract<br>SUB | 97 | 90 | 91 | 92 | 93 | 94 | 95 | 96 | DD<br>96<br>d | FD<br>96<br>d | D6<br>n |
| Subtract with Carry<br>SBC | 9F | 98 | 99 | 9A | 9B | 9C | 9D | 9E | DD<br>9E<br>d | FD<br>9E<br>d | DE<br>n |
| AND | A7 | A0 | A1 | A2 | A3 | A4 | A5 | A6 | DD<br>A6<br>d | FD<br>A6<br>d | E6<br>n |
| XOR | AF | A8 | A9 | AA | AB | AC | AD | AE | DD<br>AE<br>d | FD<br>AE<br>d | EE<br>n |
| OR | B7 | B0 | B1 | B2 | B3 | B4 | B5 | B6 | DD<br>B6<br>d | FD<br>B6<br>d | F6<br>n |
| Compare<br>CP | BF | B8 | B9 | BA | BB | BC | BD | BE | DD<br>BE<br>d | FD<br>BE<br>d | FE<br>n |
| Increment<br>INC | 3C | 04 | 0C | 14 | 1C | 24 | 2C | 34 | DD<br>34<br>d | FD<br>34<br>d | |
| Decrement<br>DEC | 3D | 05 | 0D | 15 | 1D | 25 | 2D | 35 | DD<br>35<br>d | FD<br>35<br>d | |
[Table 11. 8-Bit Arithmetic and Logic]

::: info Note:
See the [8-Bit Arithmetic Group](instructions/#_8-bit-arithmetic-group) instruction cards.
:::

The result of the operation is placed in the Accumulator with the exception of the compare (CP) instruction, which leaves the Accumulator unchanged. All of these operations effect the Flag Register as a result of a specified operation.

The INC and DEC instructions specify a register or a memory location as both the source and the destination of the result. When the source operand is addressed using the index registers, the displacement must directly follow. With immediate addressing, the actual operand directly follows. As an example, the AND `07h` instruction is shown in Figure 38.

![Example of an AND Instruction Sequence showing Address A holding Op Code E6 and Address A+1 holding Operand 07](images/fig-38.svg)

Figure 38. Example of an AND Instruction Sequence {.caption}

Assuming that the Accumulator contains the value `F3h`, the result of `03h` is placed in the Accumulator:

```text
Accumulator before operation       1111 0011 = F3h
Operand                            0000 0111 = 07h
Result to Accumulator              0000 0011 = 03h
```

The Add (ADD) instruction performs a binary add between the data in the source location and the data in the Accumulator. The Subtract (SUB) instruction performs a binary subtraction. When an Add with Carry (ADC) or Subtract with Carry (SBC) instruction is specified, the Carry flag is also added or subtracted, respectively. The flags and the Decimal Adjust (DAA) instruction in the Z80 CPU allow arithmetic operations for processing the following items:

- Multiprecision packed BCD numbers
- Multiprecision signed or unsigned binary numbers
- Multiprecision two’s complement signed numbers

Other instructions in this group are the Logical And (AND), Logical Or (OR), Exclusive Or (XOR), and Compare (CP) instructions.

Five general-purpose arithmetic instructions operate on the Accumulator or Carry flag. These five instructions are listed in Table 12.

| | |
| --- | --- |
| Decimal Adjust Accumulator (DAA) | 27 |
| Complement Accumulator (CPL) | 2F |
| Negate Accumulator (NEG)<br>(two’s complement | ED<br>44 |
| Complement Carry Flag (CCF) | 3F |
| Set Carry Flag (SCF) | 37 |
[Table 12. General-Purpose AF Operation]

::: info Note:
See the [General-Purpose Arithmetic and CPU Control Groups](instructions/#general-purpose-arithmetic-and-cpu-control-groups) instruction cards.
:::

The decimal adjust instruction can adjust for subtraction and addition, making BCD arithmetic operations simple.

::: info Notes:
1. To allow for this operation, the N flag is used. This flag is set if the most recent arithmetic operation was a Subtract. The Negate Accumulator (NEG) instruction forms the two’s complement of the number in the Accumulator.
2. A Reset Carry instruction is not included in the Z80 CPU, because this operation can be easily achieved through other instructions such as a logical AND of the Accumulator with itself.
:::

Table 12 lists all of the 16-bit arithmetic operations between 16-bit registers. There are five groups of instructions, including the Add with Carry and Subtract with Carry instructions; ADC and SBC affect all of the flags. These two groups simplify address calculation or other 16-bit arithmetic operations.

| || Source ||||||
| Destination | | BC | DE | HL | SP | IX | IY |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Add (ADD) | HL | 09 | 19 | 29 | 39 | | |
| | IX | DD<br>09 | DD<br>19 | | DD<br>39 | DD<br>29 | |
| | IY | FD<br>09 | FD<br>19 | | FD<br>39 | | FD<br>29 |
| Add with Carry and set ADC flags | HL | ED<br>4A | ED<br>5A | ED<br>6A | ED<br>7A | | |
| Subtract with Carry and set SBC flags | HL | ED<br>42 | ED<br>52 | ED<br>62 | ED<br>72 | | |
| Increment (INC) || 03 | 13 | 23 | 33 | DD<br>23 | FD<br>23 |
| Decrement (DEC) || DB | 1B | 2B | 3B | DD<br>2B | FD<br>2B |
[Table 13. 16-Bit Arithmetic]

::: info Note:
See the [16-Bit Arithmetic Group](instructions/#_16-bit-arithmetic-group) instruction cards.
:::
