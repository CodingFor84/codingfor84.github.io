---
source: z80_cpu_user_manual.pdf
pdfPages: "35-45"
printedPages: "21-31"
section: Hardware and Software Implementation
pageCoverage: "35 full; 36 full; 37 full; 38 full; 39 full; 40 full; 41 full; 42 full; 43 full; 44 full; 45 full"
possibleTypos:
  - "Figure 20 (PDF 37): 256 Bytes RAM ends at 04FFFh (should be 04FFh)"
  - "Figure 23 (PDF 39): Page 1 reads (1000 to 1FFFF) and Page 0 reads (0000 to 0FFFF) — extra F digit"
  - "The main alternate and index registers (PDF 40) — missing comma after main"
  - "18-bit data quantities (PDF 40) — should be 16-bit data quantities"
  - "CPL (NOR) (PDF 40) — CPL is one's complement (NOT), not NOR"
  - "packed BCD format (two BCD digits/byte) The operation (PDF 41) — missing period before The"
  - "Table 2 (PDF 44), stmt 27: Object Code dd2a2600 wraps final 0 onto next line in PDF"
  - "Table 2 (PDF 44), stmt 30: Location printed as goof (OCR artifact for 000f)"
  - "Table 2 (PDF 44), stmt 32: jr pc, noex–$ (OCR artifact for nc)"
  - "Table 2 (PDF 44), stmt 34: ld (ix+i), d (OCR artifact for (ix+1))"
  - "Table 2 (PDF 44), stmt 36: Location printed as 0010 (OCR artifact for 001d)"
  - "Table 3 (PDF 45), stmt 24: Object Code printed as if (OCR artifact for 1f)"
  - "Table 3 (PDF 45), stmt 27: Location printed as good (OCR artifact for 000d)"
  - "Table 3 (PDF 45), stmt 29: ex de, h l; (stray space inside hl)"
  - "Table 3 (PDF 45), stmt 30: Location printed as goof (OCR artifact for 000f)"
---

## Hardware and Software Implementation

This chapter is an introduction to implementing systems that use the Z80 CPU. Figure 18 shows a simple Z80 system.

![Minimum Z80 Computer System block diagram showing OSC, +5V Power Supply, Z80 CPU, 8K Bit ROM, and Z80-PIO connected via address, data, and control buses](images/fig-18.svg)

Figure 18. Minimum Z80 Computer System {.caption}

### Minimum System Hardware

Any Z80 system must include the following hardware elements:

- 5 V power supply
- Oscillator
- Memory devices
- I/O circuits
- CPU

Because the Z80 CPU requires only a single 5 V power supply, most small systems can be implemented using only this single supply.

The external memory can be any mixture of standard RAM, ROM, or PROM. In Figure 18, a single 8 Kb (1 KB) ROM comprises the entire memory system. The Z80 internal register configuration contains sufficient read/write storage, requiring no external RAM memory.

I/O circuits allow computer systems to interface with the external devices. In Figure 18, the output is an 8-bit control vector and the input is an 8-bit status word. The input data can be gated to the data bus using any standard three-state driver while the output data can be latched with any type of standard TTL latch. A Z80 PIO serves as the I/O circuit. This single circuit attaches to the data bus as indicated and provides the required 16 bits of TTL-compatible I/O. Refer to the Z80 CPU Peripherals User Manual (UM0081) to learn more about the operation of this circuit. This powerful computer is built with only three LSI circuits, a simple oscillator, and a single 5V power supply.

### Adding RAM

Most computer systems require some external read/write memory for data storage and stack implementation. Figure 19 shows how 256 bytes of static memory are added to the example shown in Figure 18.

![ROM and RAM Implementation schematic showing one 1K x 8 ROM and two 256 x 4 RAM chips connected to Address Bus A7-A0, Data Bus D7-D0, and control signals MREQ, RD, WR, and A10](images/fig-19.svg)

Figure 19. ROM and RAM Implementation {.caption}

The memory space is assumed to be organized as shown in Figure 20.

![RAM Memory Space Organization diagram showing 1 Kbyte ROM from 0000h to 03FFh and 256 Bytes RAM from 0400h to 04FFFh](images/fig-20.svg)

Figure 20. RAM Memory Space Organization {.caption}

In Figure 20, the address space is portrayed in hexadecimal notation. Address bit A10 separates the ROM space from the RAM space, allowing this address to be used for the chip select function. For larger amounts of external ROM or RAM, a simple TTL decoder is required to form the chip selects.

### Memory Speed Control

Slow memories can reduce costs for many applications. The [WAIT]{.overline} line on the CPU allows the Z80 to operate with any speed memory. Memory access time requirements, which are covered in the [Memory Read Or Write](timing#memory-read-or-write) section, are most severe during the [M1]{.overline} cycle instruction fetch. All other memory access cycles complete in an additional one half clock cycle. Hence, it is sometimes appropriate to add one wait state to the [M1]{.overline} cycle so slower memories can be used.

Figure 21 is an example of a simple circuit that accomplishes this objective. This circuit can be changed to add a single wait state to any memory access, as indicated in Figure 22.

![Adding One Wait State to an M1 Cycle circuit using two 7474 D flip-flops with timing diagram for CLK, M1, and WAIT across T1, T2, TW, T3, T4](images/fig-21.svg)

Figure 21. Adding One Wait State to an M1 Cycle {.caption}

![Adding One Wait State to Any Memory Cycle circuit using two 7474 D flip-flops and a 7400 NAND gate with timing diagram for CLK, MREQ, and WAIT across T1, T2, TW](images/fig-22.svg)

Figure 22. Adding One Wait State to Any Memory Cycle {.caption}

### Interfacing Dynamic Memories

Each individual dynamic RAM space includes its own specifications that require minor modifications to the examples provided here.

Figure 23 shows the logic necessary to interface 8 KB of dynamic RAM using 18-pin 4K dynamic memories. This logic assumes that the RAMs are the only memory in the system so that A12 is used to select between the two pages of memory. During refresh time, all memories in the system must be read. The CPU provides the correct refresh address on lines A0 through A6. When adding more memory to the system, it is necessary to replace only the two gates that operate on A12 with a decoder that operates on all required address bits. Address buffers and data bus buffers are generally required for larger systems.

![Interfacing Dynamic RAM Memory Spaces logic diagram showing RFSH, MREQ, A12, A11-A0, D7-D0, and WR connected through gates to two 4K x 8 RAM Arrays for Page 1 and Page 0](images/fig-23.svg)

Figure 23. Interfacing Dynamic RAM Memory Spaces {.caption}

### Software Implementation Examples

The Z80 instruction set provides the user with a large number of operations to control the Z80 CPU. The main alternate and index registers can hold arithmetic and logical operations, form memory addresses, or act as fast-access storage for frequently used data.

Information can be moved directly from register to register, memory to memory, memory to registers, or from registers to memory. In addition, register contents and register/memory contents can be exchanged without using temporary storage. In particular, the contents of main and alternate registers can be completely exchanged by executing only two instructions, EX and EXX. This register exchange procedure can be used to separate the set of working registers from different logical procedures or to expand the set of available registers in a single procedure.

Storage and retrieval of data between pairs of registers and memory can be controlled on a last-in first-out basis through PUSH and POP instructions that utilize a special Stack Pointer (SP) Register. This stack register is available both to manipulate data and to automatically store and retrieve addresses for subroutine linkage. When a subroutine is called, for example, the address following the CALL instruction is placed on the top of the pushdown stack pointed to by SP. When a subroutine returns to the calling routine, the address on the top of the stack is used to set the program counter for the address of the next instruction. The stack pointer is adjusted automatically to reflect the current top stack position during PUSH, POP, CALL, and RET instructions. This stack mechanism allows pushdown data stacks and subroutine calls to be nested to any practical depth because the stack area can potentially be as large as memory space.

The sequence of instruction execution can be controlled by six different flags (carry, zero, sign, parity/overflow, add/subtract, half-carry), which reflect the results of arithmetic, logical, shift, and compare instructions. After the execution of an instruction that sets a flag, that flag can be used to control a conditional jump or return instruction. These instructions provide logical control following the manipulation of single bit, 8-bit byte, or 18-bit data quantities.

A full set of logical operations, including AND, OR, XOR (exclusive-OR), CPL (NOR), and NEG (two’s complement) are available for Boolean operations between the Accumulator and all other 8-bit registers, memory locations, or immediate operands.

In addition, a full set of arithmetic and logical shifts in both directions are available which operate on the contents of all 8-bit primary registers or directly on any memory location. The carry flag can be included or set by these shift instructions to provide both the testing of shift results and to link register/register or register/memory shift operations.

### Specific Z80 Instruction Examples

#### Example 1

When a 737-byte data string in memory location DATA must be moved to location BUFFER, the operation is programmed as follows:

```asm
    LD   HL, DATA        ;START ADDRESS OF DATA STRING
    LD   DE, BUFFER      ;START ADDRESS OF TARGET BUFFER
    LD   BC, 737         ;LENGTH OF DATA STRING
    LDIR                 ;MOVE STRING–TRANSFER MEMORY POINTED
                         ;TO BY HL INTO MEMORY LOCATION POINTED
                         ;TO BY DE INCREMENT HL AND DE,
                         ;DECREMENT BC PROCESS UNTIL BC = 0
```

Eleven bytes are required for this operation and each byte of data is moved in 21 clock cycles.

#### Example 2

A string in memory (limited to a maximum length of 132 characters) starting at location DATA is to be moved to another memory location starting at location BUFFER until an ASCII $ (used as a string delimiter) is found. This operation is performed as follows:

```asm
      LD   HL, DATA      ;STARTING ADDRESS OF DATA STRING
      LD   DE, BUFFER    ;STARTING ADDRESS OF TARGET BUFFER
      LD   BC, 132       ;MAXIMUM STRING LENGTH
      LD   A, '$'        ;STRING DELIMITER CODE
LOOP: CP (HL)            ;COMPARE MEMORY CONTENTS WITH
                         ;DELIMITER
      JR   Z, END-$      ;GO TO END IF CHARACTERS EQUAL
      LDI                ;MOVE CHARACTER (HL) to (DE)
                         ;INCREMENT HL AND DE, DECREMENT BC
      JP   PE, LOOP      ;GO TO LOOP IF MORE CHARACTERS
END:                     ;OTHERWISE, FALL THROUGH
                         ;NOTE: P/V FLAG IS USED
                         ;TO INDICATE THAT REGISTER BC WAS
                         ;DECREMENTED TO ZERO
```

Nineteen bytes are required for this operation.

#### Example 3

A 16-digit decimal number is shifted as depicted in Figure 24. This shift is performed to mechanize BCD multiplication or division. The 16-digit decimal number is represented in packed BCD format (two BCD digits/byte) The operation is programmed as follows:

```asm
       LD   HL, DATA     ;ADDRESS OF FIRST BYTE
       LD   B, COUNT     ;SHIFT COUNT
       XOR  A            ;CLEAR ACCUMULATOR
ROTAT: RLD               ;ROTATE LEFT low-order DIGIT IN ACC
                         ;WITH DIGITS IN (HL)
       INC  HL           ;ADVANCE MEMORY POINTER.
       DJNZ ROTAT-$      ;DECREMENT B AND GO TO ROTAT IF
                         ;B IS NOT ZERO, OTHERWISE FALL
                         ;THROUGH
```

Eleven bytes are required for this operation.

![Shifting of BCD Digits/Bytes diagram showing packed BCD digit nibble shifts across 8 bytes with 0 shifted in at the bottom](images/fig-24.svg)

Figure 24. Shifting of BCD Digits/Bytes {.caption}

#### Example 4

One number is to be subtracted from another number, both of which exist in packed BCD format and are of equal but varying length. The result is stored in the location of the minuend. The operation is programmed as follows:

```asm
        LD   HL, ARG1     ;ADDRESS OF MINUEND
        LD   DE, ARG2     ;ADDRESS OF SUBTRAHEND
        LD   B, LENGTH    ;LENGTH OF TWO ARGUMENTS
        AND  A            ;CLEAR CARRY FLAG
SUBDEC: LD   A, (DE)      ;SUBTRAHEND TO ACC
        SBC  A, (HL)      ;SUBTRACT (HL) FROM ACC
        DAA               ;ADJUST RESULT TO DECIMAL CODED VALUE
        LD   (HL), A      ;STORE RESULT
        INC  HL           ;ADVANCE MEMORY POINTERS
        INC  DE
        DJNZ SUBDEC–$     ;DECREMENT B AND GO TO SUBDEC
                          ;IF B
                          ;NOT ZERO, OTHERWISE FALL
                          ;THROUGH
```

Seventeen bytes are required for this operation.

### Programming Task Examples

As indicated in Table 2, this example program sorts an array of numbers to ascending order, using a standard exchange sorting algorithm. These numbers range from 0 to 255.

| Location | Object Code | Statement | Source Statement |
| --- | --- | --- | --- |
| | | 1 | `; standard exchange (bubble) sort routine` |
| | | 2 | `;` |
| | | 3 | `; at entry: hl contains address of data` |
| | | 4 | `c contains number of elements to be sorted` |
| | | 5 | `(1 < c < 256)` |
| | | 6 | `;` |
| | | 7 | `; at exit data sorted in ascending order` |
| | | 8 | `;` |
| | | 9 | `; use of registers` |
| | | 10 | `;` |
| | | 11 | `; register contents` |
| | | 12 | `;` |
| | | 13 | `; a temporary storage for calculations` |
| | | 14 | `; b counter for data array` |
| | | 15 | `; c length of data array` |
| | | 16 | `; d first element in comparison` |
| | | 17 | `; e second element in comparison` |
| | | 18 | `; h flag to indicate exchange` |
| | | 19 | `; l unused` |
| | | 20 | `; ix pointer into data array` |
| | | 21 | `; iy unused` |
| | | 22 | `;` |
| `0000` | `222600` | 23 | `sort: ld (data), hl ; save data address` |
| `0003` | `cb84` | 24 | `loop: res flag, h ; initialize exchange flag` |
| `0005` | `41` | 25 | `ld b, c ; initialize length counter` |
| `0006` | `05` | 26 | `dec b ; adjust for testing` |
| `0007` | `dd2a2600` | 27 | `ld ix, (data) ; initialize array pointer` |
| `000b` | `dd7e00` | 28 | `next: ld a, (ix) ; first element in comparison` |
| `000e` | `57` | 29 | `ld d, a ; temporary storage for element` |
| `goof` | `dd5e01` | 30 | `ld e, (ix+1) ; second element in comparison` |
| `0012` | `93` | 31 | `sub e ; comparison first to second` |
| `0013` | `3008` | 32 | `jr pc, noex–$ ; if first > second, no jump` |
| `0015` | `dd7300` | 33 | `ld (ix), e ; exchange array elements` |
| `0018` | `dd7201` | 34 | `ld (ix+i), d` |
| `001b` | `cbc4` | 35 | `set flag, h ; record exchange occurred` |
| `0010` | `dd23` | 36 | `noex: inc ix ; point to next data element` |
| `001f` | `10ea` | 37 | `djnz next–$ ; count number of comparisons` |
| | | 38 | `; repeat if more data pairs` |
| `0021` | `cb44` | 39 | `bit flag, h ; determine if exchange occurred` |
| `0023` | `20de` | 40 | `jr nz, loop–$ ; continue if data unsorted` |
| `0025` | `c9` | 41 | `ret ; otherwise, exit` |
| | | 42 | `;` |
| `0026` | | 43 | `flag: equ 0 ; designation of flag bit` |
| `0026` | | 44 | `data: defs 2 ; storage for data address` |
| | | 45 | `end` |

[Table 2. Bubble Listing]


The program outlined in Table 3 multiplies two unsigned 16-bit integers, leaving the result in the HL register pair.

| Location | Object Code | Statement | Source Statement |
| --- | --- | --- | --- |
| `0000` | | 1 | `mult:; unsigned sixteen bit integer multiply.` |
| | | 2 | `; on entrance: multiplier in de.` |
| | | 3 | `; multiplicand in hl.` |
| | | 4 | `;` |
| | | 5 | `; on exit result in hl.` |
| | | 6 | `;` |
| | | 7 | `; register uses:` |
| | | 8 | `;` |
| | | 9 | `;` |
| | | 10 | `; h high-order partial result` |
| | | 11 | `; l low-order partial result` |
| | | 12 | `; d high-order multiplicand` |
| | | 13 | `; e low-order multiplicand` |
| | | 14 | `; b counter for number of shifts` |
| | | 15 | `; c high-order bits of multiplier` |
| | | 16 | `; a low-order bits of multiplier` |
| | | 17 | `;` |
| `0000` | `0610` | 18 | `ld b, 16; number of bits-initialize` |
| `0002` | `4a` | 19 | `ld c, d; move multiplier` |
| `0003` | `7b` | 20 | `ld a, e;` |
| `0004` | `eb` | 21 | `ex de, hl; move multiplicand` |
| `0005` | `210000` | 22 | `ld hl, 0; clear partial result` |
| `0008` | `cb39` | 23 | `mloop: srl c; shift multiplier right` |
| `000a` | `if` | 24 | `rra least-significant bit is` |
| | | 25 | `; in carry.` |
| `000b` | `3001` | 26 | `jr nc, noadd–$; if no carry, skip the add.` |
| `good` | `19` | 27 | `add hl, de; else add multiplicand to` |
| | | 28 | `; partial result.` |
| `000e` | `eb` | 29 | `noadd: ex de, h l; shift multiplicand left` |
| `goof` | `29` | 30 | `add hl, hl; by multiplying it by two.` |
| `0010` | `eb` | 31 | `ex de, hl;` |
| `0011` | `10f5` | 32 | `djnz mloop–$; repeat until no more bits.` |
| `0013` | `c9` | 33 | `ret;` |
| | | 34 | `end;` |

[Table 3. Multiply Listing]
