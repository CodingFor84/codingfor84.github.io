---
title: Z80 Instruction Set
---

# Z80 Instruction Set

Complete reference for all 150 Z80 CPU instructions, grouped by what they do. Each row gives a plain summary of the instruction and when to use it alongside its symbolic operation. New to the bit-box diagrams on the detail pages? See [How to Read Z80 Opcode & Register Tables](../reading-opcode-tables).

## 8-Bit Load

Move a single byte between registers, constants, and RAM.

- **`LD` (8-bit):** Copy a byte from one place to another—between two registers, from a fixed number, or to/from a memory address (`(HL)`, `(BC)`, `(DE)`, `(nn)`, `(IX+d)`, `(IY+d)`). Also covers special registers `I` (interrupt table) and `R` (refresh counter, often used as a quick random seed).

| Instruction | Operation | What it does & when to use it |
| --- | --- | --- |
| [`LD r, r'`](ld-r-r-prime) | r ← r′ | Copy a single byte from one 8-bit register to another. Use it to move values into `A` for math or save a byte in another register. |
| [`LD r, n`](ld-r-n) | r ← n | Put a fixed 8-bit number straight into a register. Use it to set loop counters, flags, or starting values. |
| [`LD r, (HL)`](ld-r-hl-ind) | r ← (HL) | Read the byte at the memory address held in `HL` into a register. Use it when walking through an array, string, or buffer with `HL`. |
| [`LD r, (IX+d)`](ld-r-ix-d) | r ← (IX+d) | Read a byte from memory at address `IX + d` (signed offset `d`, −128 to +127). Useful for reading fields from a data structure or stack frame. |
| [`LD r, (IY+d)`](ld-r-iy-d) | r ← (IY+d) | Read a byte from memory at address `IY + d`. On TI-84+, `IY` points to TI-OS system flags, so avoid changing `IY` while OS routines are active. |
| [`LD (HL), r`](ld-hl-ind-r) | (HL) ← r | Write a register's byte into memory at the address in `HL`. Use it to fill buffers or store results as you step through memory. |
| [`LD (IX+d), r`](ld-ix-d-r) | (IX+d) ← r | Write a register's byte into memory at `IX + d`. Handy for updating a specific field inside a struct or record. |
| [`LD (IY+d), r`](ld-iy-d-r) | (IY+d) ← r | Write a register's byte into memory at `IY + d`. Commonly used on TI-84+ to update a whole TI-OS flag byte at once. |
| [`LD (HL), n`](ld-hl-ind-n) | (HL) ← n | Write a fixed byte straight into memory at `HL` without using another register. Handy for clearing or setting a single byte in place. |
| [`LD (IX+d), n`](ld-ix-d-n) | (IX+d) ← n | Write a fixed byte straight into memory at `IX + d`. Useful for initialising a struct field to a constant. |
| [`LD (IY+d), n`](ld-iy-d-n) | (IY+d) ← n | Write a fixed byte straight into memory at `IY + d`. Used on TI-84+ to reset a system flag byte (such as `(IY+textFlags), 0`). |
| [`LD A, (BC)`](ld-a-bc-ind) | A ← (BC) | Read the byte at memory address `BC` into `A`. Useful when `HL` is already busy pointing somewhere else. |
| [`LD A, (DE)`](ld-a-de-ind) | A ← (DE) | Read the byte at memory address `DE` into `A`. Useful when working with two pointers at once (for example, `HL` and `DE`). |
| [`LD A, (nn)`](ld-a-nn-ind) | A ← (nn) | Read a byte from a fixed memory address `nn` straight into `A`. Use it to read a global variable without loading its address into `HL` first. |
| [`LD (BC), A`](ld-bc-ind-a) | (BC) ← A | Write `A` to memory at the address in `BC`. Useful when `BC` holds a secondary pointer. |
| [`LD (DE), A`](ld-de-ind-a) | (DE) ← A | Write `A` to memory at the address in `DE`. Often used when copying bytes from `(HL)` to `(DE)`. |
| [`LD (nn), A`](ld-nn-ind-a) | (nn) ← A | Write `A` directly to a fixed memory address `nn`. Use it to save a single-byte global variable. |
| [`LD A, I`](ld-a-i) | A ← I | Copy the interrupt vector register `I` into `A` and copy the interrupt-enable state into the `P/V` flag. Rarely needed outside custom Interrupt Mode 2 handlers. |
| [`LD A, R`](ld-a-r) | A ← R | Copy the CPU's fast-changing memory refresh counter `R` into `A`. Commonly used as a quick, low-cost random seed. |
| [`LD I, A`](ld-i-a) | I ← A | Set the high byte of the Interrupt Mode 2 vector table address from `A`. Used only when installing a custom `IM 2` interrupt table. |
| [`LD R, A`](ld-r-a) | R ← A | Set the memory refresh counter `R` from `A`. Almost never needed in normal calculator programs. |

## 16-Bit Load

Move 16-bit numbers, memory addresses (pointers), and stack values.

- **`LD` (16-bit):** Load a 16-bit constant or RAM value into a register pair (`BC`, `DE`, `HL`, `IX`, `IY`, `SP`), save a register pair to RAM, or set the stack pointer `SP`.
- **`PUSH` / `POP`:** Save a 16-bit register pair onto the stack so you can reuse those registers safely, then restore them in reverse order with `POP`.

| Instruction | Operation | What it does & when to use it |
| --- | --- | --- |
| [`LD dd, nn`](ld-dd-nn) | dd ← nn | Load a fixed 16-bit number or label address into `BC`, `DE`, `HL`, or `SP`. Use it to point to strings, buffers, or set a 16-bit counter. |
| [`LD IX, nn`](ld-ix-nn) | IX ← nn | Load a fixed 16-bit address or value into `IX`. Use it to point `IX` at a table, sprite, or struct. |
| [`LD IY, nn`](ld-iy-nn) | IY ← nn | Load a fixed 16-bit address or value into `IY`. On TI-84+, restore `IY` to `flags` (`$89F0`) before calling TI-OS routines. |
| [`LD HL, (nn)`](ld-hl-nn-ind) | H ← (nn+1), L ← (nn) | Read a 16-bit little-endian value from memory address `nn` into `HL`. Fast and compact—use it to load a 16-bit variable or saved pointer. |
| [`LD dd, (nn)`](ld-dd-nn-ind) | ddH ← (nn+1), ddL ← (nn) | Read a 16-bit value from memory address `nn` into `BC`, `DE`, `HL`, or `SP`. Use it to restore a saved pointer or stack pointer. |
| [`LD IX, (nn)`](ld-ix-nn-ind) | IXH ← (nn+1), IXL ← (nn) | Read a 16-bit value from memory address `nn` into `IX`. Useful when a struct pointer is stored in RAM. |
| [`LD IY, (nn)`](ld-iy-nn-ind) | IYH ← (nn+1), IYL ← (nn) | Read a 16-bit value from memory address `nn` into `IY`. Rarely needed on TI-84+ unless saving and restoring `IY`. |
| [`LD (nn), HL`](ld-nn-ind-hl) | (nn+1) ← H, (nn) ← L | Save `HL` as a 16-bit little-endian value at memory address `nn`. Use it to store a 16-bit variable or pointer in RAM. |
| [`LD (nn), dd`](ld-nn-ind-dd) | (nn+1) ← ddH, (nn) ← ddL | Save `BC`, `DE`, `HL`, or `SP` to memory address `nn`. Often used to back up `SP` before changing the stack. |
| [`LD (nn), IX`](ld-nn-ind-ix) | (nn+1) ← IXH, (nn) ← IXL | Save `IX` to memory address `nn`. Use it to store an index pointer in RAM. |
| [`LD (nn), IY`](ld-nn-ind-iy) | (nn+1) ← IYH, (nn) ← IYL | Save `IY` to memory address `nn`. Use it if you need to temporarily repurpose `IY` and restore it later. |
| [`LD SP, HL`](ld-sp-hl) | SP ← HL | Set the stack pointer `SP` to the address in `HL`. Used when switching to a custom stack or cleaning up stack space. |
| [`LD SP, IX`](ld-sp-ix) | SP ← IX | Set the stack pointer `SP` to the address in `IX`. Useful when tearing down a stack frame anchored by `IX`. |
| [`LD SP, IY`](ld-sp-iy) | SP ← IY | Set the stack pointer `SP` to the address in `IY`. Rarely used on TI-84+ because TI-OS expects `IY` to stay on `flags`. |
| [`PUSH qq`](push-qq) | (SP − 2) ← qqL, (SP − 1) ← qqH | Save a register pair (`AF`, `BC`, `DE`, or `HL`) onto the stack. Use it to preserve registers across a loop or `CALL`, then restore them with `POP`. |
| [`PUSH IX`](push-ix) | (SP − 2) ← IXL, (SP − 1) ← IXH | Save `IX` onto the stack. Use it at the start of a routine that modifies `IX`. |
| [`PUSH IY`](push-iy) | (SP − 2) ← IYL, (SP − 1) ← IYH | Save `IY` onto the stack. Essential on TI-84+ if a routine needs to borrow `IY` temporarily. |
| [`POP qq`](pop-qq) | qqH ← (SP+1), qqL ← (SP) | Pull the top 16-bit value off the stack into `AF`, `BC`, `DE`, or `HL`. Always pair with `PUSH` in reverse order so `SP` stays balanced. |
| [`POP IX`](pop-ix) | IXH ← (SP+1), IXL ← (SP) | Pull the top 16-bit value off the stack into `IX`. Use it to restore `IX` before returning from a routine. |
| [`POP IY`](pop-iy) | IYH ← (SP+1), IYL ← (SP) | Pull the top 16-bit value off the stack into `IY`. Use it to restore TI-OS's `flags` pointer after borrowing `IY`. |

## Exchange, Block Transfer, and Search

Swap registers quickly, copy chunks of memory, or scan memory for a matching byte.

- **`EX` / `EXX`:** Swap two registers (`DE` and `HL`), swap with the CPU's shadow register set (`AF'`, `BC'`, `DE'`, `HL'`), or swap a register with the top of the stack—fast ways to juggle values without extra `LD` instructions.
- **`LDI` / `LDIR` / `LDD` / `LDDR`:** Copy bytes from `(HL)` to `(DE)` while counting `BC` down—either one byte at a time (`LDI`/`LDD`) or an entire block automatically (`LDIR` forward, `LDDR` backwards for overlapping copies).
- **`CPI` / `CPIR` / `CPD` / `CPDR`:** Scan forward or backwards through memory starting at `HL` to find the first byte matching `A` (such as a `0` terminator in a string).

| Instruction | Operation | What it does & when to use it |
| --- | --- | --- |
| [`EX DE, HL`](ex-de-hl) | DE ↔ HL | Swap `DE` and `HL` in a single fast instruction. Use it whenever you need to do `HL`-only math on a value sitting in `DE`, or flip source and destination pointers. |
| [`EX AF, AF'`](ex-af-af-prime) | AF ↔ AF′ | Swap `A` and the flags register with their shadow copies (`AF′`). A fast way to stash `A` and flags without touching the stack. |
| [`EXX`](exx) | BC ↔ BC′, DE ↔ DE′, HL ↔ HL′ | Swap `BC`, `DE`, and `HL` with their shadow set all at once. Great for fast inner loops or interrupt handlers (disable interrupts if an ISR also uses `EXX`). |
| [`EX (SP), HL`](ex-sp-ind-hl) | H ↔ (SP+1), L ↔ (SP) | Swap `HL` with the 16-bit value on top of the stack. Handy for swapping a saved register with `HL` without needing a spare register. |
| [`EX (SP), IX`](ex-sp-ind-ix) | IXH ↔ (SP+1), IXL ↔ (SP) | Swap `IX` with the 16-bit value on top of the stack. Useful in low-level stack-frame tricks. |
| [`EX (SP), IY`](ex-sp-ind-iy) | IYH ↔ (SP+1), IYL ↔ (SP) | Swap `IY` with the 16-bit value on top of the stack. Rarely used in everyday code. |
| [`LDI`](ldi) | (DE) ← (HL), DE ← DE + 1, HL ← HL + 1, BC ← BC − 1 | Copy one byte from `(HL)` to `(DE)`, advance both pointers by 1, and count `BC` down by 1. Use it when you want to do extra work per byte (or unroll a fast copy loop). |
| [`LDIR`](ldir) | repeat {(DE) ← (HL), DE++, HL++, BC−−} while BC ≠ 0 | Copy `BC` bytes from `(HL)` to `(DE)` in one instruction. The go-to way to copy buffers, clear the screen (`plotSScreen`), or move data forward in memory. |
| [`LDD`](ldd) | (DE) ← (HL), DE ← DE − 1, HL ← HL − 1, BC ← BC − 1 | Copy one byte from `(HL)` to `(DE)`, step both pointers backwards by 1, and decrement `BC`. Use it when copying overlapping memory upwards one step at a time. |
| [`LDDR`](lddr) | repeat {(DE) ← (HL), DE−−, HL−−, BC−−} while BC ≠ 0 | Copy `BC` bytes backwards from `(HL)` to `(DE)`. Use it when the destination overlaps and starts *above* the source, so you don't overwrite bytes before reading them. |
| [`CPI`](cpi) | A − (HL), HL ← HL + 1, BC ← BC − 1 | Compare `A` with the byte at `(HL)`, advance `HL`, and decrement `BC`. Sets `Z` if they match; useful for custom step-by-step searches. |
| [`CPIR`](cpir) | repeat {A − (HL), HL++, BC−−} until match or BC = 0 | Scan forward through `BC` bytes starting at `HL` until a byte matches `A` (or `BC` hits 0). Great for finding a null terminator (`0`) or delimiter in a string. |
| [`CPD`](cpd) | A − (HL), HL ← HL − 1, BC ← BC − 1 | Compare `A` with `(HL)`, step `HL` backwards, and decrement `BC`. Useful for stepping backwards through a buffer. |
| [`CPDR`](cpdr) | repeat {A − (HL), HL−−, BC−−} until match or BC = 0 | Scan backwards through `BC` bytes starting at `HL` until a byte matches `A` (or `BC` hits 0). Handy for finding the last occurrence of a byte in a buffer. |

## 8-Bit Arithmetic

Do 8-bit maths, bitwise logic, comparisons, and +1/−1 counting (most results go into `A`).

- **`ADD` / `ADC`:** Add a byte to `A`. Use `ADC` (add with carry) to chain multi-byte addition.
- **`SUB` / `SBC`:** Subtract a byte from `A`. Use `SBC` (subtract with carry/borrow) to chain multi-byte subtraction.
- **`AND` / `OR` / `XOR`:** Combine bits in `A` to mask off bits (`AND`), turn bits on (`OR`), or toggle bits and zero `A` (`XOR A`).
- **`CP`:** Compare `A` with another byte without changing `A`, setting the flags for a conditional jump.
- **`INC` / `DEC`:** Add or subtract 1 on any 8-bit register or memory byte (neither touches the carry flag `CY`).

| Instruction | Operation | What it does & when to use it |
| --- | --- | --- |
| [`ADD A, r`](add-a-r) | A ← A + r | Add another 8-bit register to `A` and store the result in `A`. Sets the carry flag (`CY`) if the sum passes 255. |
| [`ADD A, n`](add-a-n) | A ← A + n | Add a fixed 8-bit number to `A`. Use it for small offsets, ASCII conversions (like `ADD A, '0'`), or stepping values. |
| [`ADD A, (HL)`](add-a-hl-ind) | A ← A + (HL) | Add the byte at memory address `HL` to `A`. Useful for summing bytes in an array or checksum loop. |
| [`ADD A, (IX + d)`](add-a-ix-d) | A ← A + (IX+d) | Add the byte at `IX + d` to `A`. Handy when adding a field directly from a struct. |
| [`ADD A, (IY + d)`](add-a-iy-d) | A ← A + (IY+d) | Add the byte at `IY + d` to `A`. Rarely used unless `IY` points to a data record. |
| [`ADC A, s`](adc-a-s) | A ← A + s + CY | Add a value *plus* the carry flag (`CY`) to `A`. Essential for chaining multi-byte addition (16-bit, 24-bit, or larger numbers). |
| [`SUB s`](sub-s) | A ← A − s | Subtract a register, constant, or memory byte from `A`. Sets `CY` if the result borrows (wraps below 0). |
| [`SBC A, s`](sbc-a-s) | A ← A − s − CY | Subtract a value *and* the carry flag (borrow) from `A`. Use it to chain multi-byte subtraction. |
| [`AND s`](and-s) | A ← A ∧ s | Bitwise AND `A` with a value. Use it to keep only certain bits (masking, like `AND $0F` for the low nibble) or test if `A` is zero (`AND A`). |
| [`OR s`](or-s) | A ← A ∨ s | Bitwise OR `A` with a value. Use it to turn specific bits on, or `OR A` to clear the carry flag and check if `A` is zero. |
| [`XOR s`](xor-s) | A ← A ⊕ s | Bitwise XOR `A` with a value. `XOR A` is the fastest, smallest (1-byte) way to set `A = 0` and clear carry; also used to toggle bits or draw XOR sprites. |
| [`CP s`](cp-s) | A − s | Compare `A` with a value without changing `A` (sets flags as if you ran `SUB`). Follow with `JR Z` (equal), `JR C` (`A < s`), or `JR NC` (`A ≥ s`). |
| [`INC r`](inc-r) | r ← r + 1 | Add 1 to an 8-bit register. Note: `INC` does **not** affect the carry flag (`CY`), which makes it safe inside multi-byte add loops. |
| [`INC (HL)`](inc-hl-ind) | (HL) ← (HL) + 1 | Add 1 directly to a byte in memory at `HL` without loading it into `A`. Great for incrementing a RAM counter in place. |
| [`INC (IX+d)`](inc-ix-d) | (IX+d) ← (IX+d) + 1 | Add 1 directly to the byte at `IX + d`. Handy for bumping a counter field inside a struct. |
| [`INC (IY+d)`](inc-iy-d) | (IY+d) ← (IY+d) + 1 | Add 1 directly to the byte at `IY + d`. Rarely used on TI-84+ while `IY` points to OS flags. |
| [`DEC m`](dec-m) | m ← m − 1 | Subtract 1 from an 8-bit register or memory byte (`(HL)`, `(IX+d)`, `(IY+d)`). Sets `Z` when the value hits 0; does not touch carry (`CY`). |

## General-Purpose Arithmetic and CPU Control

Adjust decimal maths, flip bits or flags, pause the CPU, and control hardware interrupts.

- **`DAA` / `CPL` / `NEG`:** Fix up `A` after decimal (BCD) maths (`DAA`), invert all bits (`CPL`), or negate a signed byte (`NEG`).
- **`CCF` / `SCF`:** Flip (`CCF`) or set (`SCF`) the carry flag directly—often used to return a yes/no status in `CY`.
- **`NOP` / `HALT`:** Burn 4 cycles for tiny delays (`NOP`), or sleep until the next interrupt to save battery (`HALT`).
- **`DI` / `EI` / `IM 0–2`:** Turn interrupts off (`DI`) or on (`EI`), and pick how the CPU responds to interrupts (TI-OS uses `IM 1`; custom game engines sometimes switch to `IM 2`).

| Instruction | Operation | What it does & when to use it |
| --- | --- | --- |
| [`DAA`](daa) | Decimal Adjust A | Fix up `A` after adding or subtracting Binary-Coded Decimal (BCD) digits so each 4-bit nibble stays `0`–`9`. Used for decimal scores or TI-OS floating-point math. |
| [`CPL`](cpl) | A ← [A]{.overline} | Flip every bit in `A` (`0` becomes `1`, `1` becomes `0` — one's complement). Handy for inverting pixel bytes or bitmasks. |
| [`NEG`](neg) | A ← 0 − A | Negate `A` (two's complement, turning `5` into `-5` / `$FB`). Use it to change the sign of a signed 8-bit number. |
| [`CCF`](ccf) | CY ← [CY]{.overline} | Flip the carry flag (`0` to `1`, or `1` to `0`). Useful when a routine returns a yes/no status in `CY` and you want the opposite. |
| [`SCF`](scf) | CY ← 1 | Set the carry flag to `1`. Often used to return an error or "true" signal in `CY` before `RET`. |
| [`NOP`](nop) | — | Do nothing for 4 clock cycles. Used for tiny timing delays (like LCD pauses) or reserving space to patch code later. |
| [`HALT`](halt) | — | Put the CPU to sleep until the next interrupt fires. Great for saving battery while waiting for a frame tick or key press (make sure interrupts are enabled with `EI` first!). |
| [`DI`](di) | IFF ← 0 | Disable maskable interrupts. Use it when talking directly to the LCD or link port, or while changing interrupt handlers so an interrupt doesn't cut in mid-operation. |
| [`EI`](ei) | IFF ← 1 | Enable maskable interrupts (takes effect after the *next* instruction). Always re-enable interrupts before returning to TI-OS or calling `HALT`. |
| [`IM 0`](im-0) | Set Interrupt Mode 0 | Tell the CPU to read an opcode from the data bus on interrupt. Not used on TI-83+/84+ hardware. |
| [`IM 1`](im-1) | Set Interrupt Mode 1 | Jump to fixed address `$0038` on every interrupt. This is TI-OS's normal interrupt mode—restore `IM 1` before exiting if you used `IM 2`. |
| [`IM 2`](im-2) | Set Interrupt Mode 2 | Jump through a custom vector table pointed to by register `I`. Used by games and shells that install their own fast custom interrupt handler. |

## 16-Bit Arithmetic

Add, subtract, and step 16-bit numbers and memory pointers.

- **`ADD` / `ADC` / `SBC` (16-bit):** Add two 16-bit pairs into `HL`, `IX`, or `IY`, or subtract with borrow (`SBC HL, ss` is also the main way to compare two 16-bit values).
- **`INC` / `DEC` (16-bit):** Step a 16-bit register pair up or down by 1. Remember that 16-bit `INC`/`DEC` do **not** update the zero flag (`Z`).

| Instruction | Operation | What it does & when to use it |
| --- | --- | --- |
| [`ADD HL, ss`](add-hl-ss) | HL ← HL + ss | Add `BC`, `DE`, `HL`, or `SP` to `HL`. Use it to advance pointers by a variable offset, or `ADD HL, HL` to double `HL` quickly. |
| [`ADC HL, ss`](adc-hl-ss) | HL ← HL + ss + CY | Add a 16-bit register pair plus carry to `HL`. Unlike `ADD HL, ss`, this also sets the `Z` and `S` flags, and chains into 32-bit addition. |
| [`SBC HL, ss`](sbc-hl-ss) | HL ← HL − ss − CY | Subtract a 16-bit register pair and carry from `HL`. The main way to compare two 16-bit values (run `OR A` first to clear `CY`, then `SBC HL, DE`). |
| [`ADD IX, pp`](add-ix-pp) | IX ← IX + pp | Add `BC`, `DE`, `IX`, or `SP` to `IX`. Use it to step `IX` forward to the next struct in an array. |
| [`ADD IY, rr`](add-iy-rr) | IY ← IY + rr | Add `BC`, `DE`, `IY`, or `SP` to `IY`. Rarely used on TI-84+ while `IY` holds the OS flags pointer. |
| [`INC ss`](inc-ss) | ss ← ss + 1 | Add 1 to `BC`, `DE`, `HL`, or `SP`. **Watch out:** 16-bit `INC` does **not** set the `Z` flag. |
| [`INC IX`](inc-ix) | IX ← IX + 1 | Add 1 to `IX` without changing any flags. Use it to advance an `IX` pointer by one byte. |
| [`INC IY`](inc-iy) | IY ← IY + 1 | Add 1 to `IY` without changing any flags. Rarely needed unless repurposing `IY`. |
| [`DEC ss`](dec-ss) | ss ← ss − 1 | Subtract 1 from `BC`, `DE`, `HL`, or `SP`. **Watch out:** 16-bit `DEC` does **not** set `Z`—check `LD A, B` / `OR C` to test if `BC` reached 0. |
| [`DEC IX`](dec-ix) | IX ← IX − 1 | Subtract 1 from `IX` without changing any flags. Use it to step an `IX` pointer backwards. |
| [`DEC IY`](dec-iy) | IY ← IY − 1 | Subtract 1 from `IY` without changing any flags. Rarely needed unless repurposing `IY`. |

## Rotate and Shift

Slide or spin the 8 bits of a byte left or right—used for fast ×2 / ÷2 maths, multi-byte shifts, and bit-level graphics.

- **`RLCA` / `RLA` / `RRCA` / `RRA`:** Fast 1-byte rotates that operate only on `A` (either wrapping bit 7↔0 directly or rotating through `CY`).
- **`RLC` / `RL` / `RRC` / `RR`:** Same rotates on *any* 8-bit register or memory byte, also updating the `Z` and `S` flags.
- **`SLA` / `SRA` / `SRL`:** Shift bits left (`SLA`, multiply by 2) or right (`SRL` for unsigned ÷2; `SRA` for signed ÷2, preserving the sign bit).
- **`RLD` / `RRD`:** Rotate 4-bit decimal (BCD) digits left or right between `A` and `(HL)`.

| Instruction | Operation | What it does & when to use it |
| --- | --- | --- |
| [`RLCA`](rlca) | ![RLCA bit-flow diagram: bit 7 of Accumulator A rotates to CY and wraps to bit 0](../images/op-rlca.svg) | Rotate `A` left by 1 bit: bit 7 wraps around to bit 0 and is copied into `CY`. Fast 1-byte way to inspect bit 7 or spin bits in `A`. |
| [`RLA`](rla) | ![RLA bit-flow diagram: Accumulator A rotates left through CY](../images/op-rla.svg) | Rotate `A` left by 1 bit *through* `CY` (old `CY` enters bit 0, bit 7 goes to `CY`). Used to shift multi-byte numbers left or feed bits in/out of `A`. |
| [`RRCA`](rrca) | ![RRCA bit-flow diagram: bit 0 of Accumulator A rotates to CY and wraps to bit 7](../images/op-rrca.svg) | Rotate `A` right by 1 bit: bit 0 wraps around to bit 7 and is copied into `CY`. Fast way to test bit 0 or swap nibbles (four `RRCA`s). |
| [`RRA`](rra) | ![RRA bit-flow diagram: Accumulator A rotates right through CY](../images/op-rra.svg) | Rotate `A` right by 1 bit *through* `CY` (old `CY` enters bit 7, bit 0 goes to `CY`). Used for multi-byte right shifts and serial bit-banging. |
| [`RLC r`](rlc-r) | ![RLC r bit-flow diagram: bit 7 of register r rotates to CY and wraps to bit 0](../images/op-rlc-r.svg) | Rotate any 8-bit register left by 1 bit, wrapping bit 7 to bit 0 and `CY`. Unlike `RLCA`, this also updates the `Z` and `S` flags. |
| [`RLC (HL)`](rlc-hl-ind) | ![RLC (HL) bit-flow diagram: bit 7 of (HL) rotates to CY and wraps to bit 0](../images/op-rlc-hl-ind.svg) | Rotate the memory byte at `(HL)` left by 1 bit in place. Useful for scrolling or rotating bitfields in RAM. |
| [`RLC (IX+d)`](rlc-ix-d) | ![RLC (IX+d) bit-flow diagram: bit 7 of (IX+d) rotates to CY and wraps to bit 0](../images/op-rlc-ix-d.svg) | Rotate the memory byte at `(IX+d)` left by 1 bit in place. |
| [`RLC (IY+d)`](rlc-iy-d) | ![RLC (IY+d) bit-flow diagram: bit 7 of (IY+d) rotates to CY and wraps to bit 0](../images/op-rlc-iy-d.svg) | Rotate the memory byte at `(IY+d)` left by 1 bit in place. |
| [`RL m`](rl-m) | ![RL m bit-flow diagram: operand m rotates left through CY](../images/op-rl-m.svg) | Rotate any register or memory byte left through `CY` (updating `Z` and `S`). Chain with `SLA` to shift 16-bit or 32-bit integers left. |
| [`RRC m`](rrc-m) | ![RRC m bit-flow diagram: bit 0 of operand m rotates to CY and wraps to bit 7](../images/op-rrc-m.svg) | Rotate any register or memory byte right by 1 bit, wrapping bit 0 to bit 7 and `CY` (updating `Z` and `S`). |
| [`RR m`](rr-m) | ![RR m bit-flow diagram: operand m rotates right through CY](../images/op-rr-m.svg) | Rotate any register or memory byte right through `CY`. Chain after `SRL` or `SRA` to shift multi-byte numbers right or divide by 2. |
| [`SLA m`](sla-m) | ![SLA m bit-flow diagram: 0 shifts into bit 0 of operand m and bit 7 shifts to CY](../images/op-sla-m.svg) | Shift bits left by 1, filling bit 0 with `0` and sending bit 7 to `CY`. Fast way to multiply an unsigned or signed byte by 2. |
| [`SRA m`](sra-m) | ![SRA m bit-flow diagram: bit 7 of operand m preserves sign while shifting right into bit 0 and CY](../images/op-sra-m.svg) | Shift bits right by 1 while keeping bit 7 (the sign bit) unchanged. Use it to divide a **signed** byte by 2 without losing its minus sign. |
| [`SRL m`](srl-m) | ![SRL m bit-flow diagram: 0 shifts into bit 7 of operand m and bit 0 shifts to CY](../images/op-srl-m.svg) | Shift bits right by 1, filling bit 7 with `0` and sending bit 0 to `CY`. Use it to divide an **unsigned** byte by 2. |
| [`RLD`](rld) | ![RLD bit-flow diagram: BCD nibble rotate left between A(3..0) and (HL)](../images/op-rld.svg) | Rotate three 4-bit nibbles left across `(HL)` and the low half of `A`. Built for shifting multi-byte BCD decimal numbers one digit left. |
| [`RRD`](rrd) | ![RRD bit-flow diagram: BCD nibble rotate right between A(3..0) and (HL)](../images/op-rrd.svg) | Rotate three 4-bit nibbles right across `(HL)` and the low half of `A`. Built for shifting multi-byte BCD decimal numbers one digit right. |

## Bit Set, Reset, and Test

Inspect or change a single bit (`0`–`7`) inside a register or memory byte without disturbing the other 7 bits.

- **`BIT`:** Check whether a single bit is `0` or `1` (sets `Z` if `0`, `NZ` if `1`).
- **`SET` / `RES`:** Force a single bit to `1` (`SET`) or `0` (`RES`)—the standard way to toggle TI-OS system flags via `(IY+offset)` or draw individual pixels.

| Instruction | Operation | What it does & when to use it |
| --- | --- | --- |
| [`BIT b, r`](bit-b-r) | Z ← [rb]{.overline} | Test whether bit `b` (`0`–`7`) of a register is `0` or `1` without changing the register. Sets `Z` if the bit is `0`, `NZ` if it is `1`. |
| [`BIT b, (HL)`](bit-b-hl-ind) | Z ← [(HL)b]{.overline} | Test bit `b` of the memory byte at `(HL)` without modifying it. Handy for checking packed status flags in RAM. |
| [`BIT b, (IX+d)`](bit-b-ix-d) | Z ← [(IX+d)b]{.overline} | Test bit `b` of the memory byte at `(IX+d)`. Useful for checking flag bits inside a struct. |
| [`BIT b, (IY+d)`](bit-b-iy-d) | Z ← [(IY+d)b]{.overline} | Test bit `b` of the memory byte at `(IY+d)`. The standard TI-84+ way to check a TI-OS system flag (such as `BIT onInterrupt, (IY+onFlags)`). |
| [`SET b, r`](set-b-r) | rb ← 1 | Force bit `b` (`0`–`7`) of a register to `1` without touching any other bits or flags. |
| [`SET b, (HL)`](set-b-hl-ind) | (HL)b ← 1 | Force bit `b` of the byte at `(HL)` to `1` in place. Great for turning on a single pixel or flag bit in RAM. |
| [`SET b, (IX+d)`](set-b-ix-d) | (IX+d)b ← 1 | Force bit `b` of the byte at `(IX+d)` to `1` in place. |
| [`SET b, (IY+d)`](set-b-iy-d) | (IY+d)b ← 1 | Force bit `b` of the byte at `(IY+d)` to `1`. The standard TI-84+ way to turn on a TI-OS flag (like `SET textInverse, (IY+textFlags)`). |
| [`RES b, m`](res-b-m) | mb ← 0 | Force bit `b` (`0`–`7`) of a register or memory byte (`(HL)`, `(IX+d)`, `(IY+d)`) to `0` without changing other bits. Standard way to clear a TI-OS flag or turn off a pixel. |

## Jump

Change where the CPU executes next—for `if`/`else` branches, loops, and jump tables.

- **`JP`:** Jump anywhere in the 64 KB address space, unconditionally (`JP nn`), based on any flag (`JP cc, nn`), or to an address held in `HL`/`IX`/`IY`.
- **`JR`:** Jump to a nearby label (−126 to +129 bytes). Smaller than `JP`, with conditional versions for `Z`, `NZ`, `C`, and `NC`.
- **`DJNZ`:** Decrement `B` and jump to a nearby label while `B` is not 0—the go-to instruction for short counting loops.

| Instruction | Operation | What it does & when to use it |
| --- | --- | --- |
| [`JP nn`](jp-nn) | PC ← nn | Jump unconditionally to any 16-bit address `nn`. Use it when the target is too far away for `JR` (more than ~127 bytes away). |
| [`JP cc, nn`](jp-cc-nn) | If cc true, PC ← nn | Jump to any 16-bit address `nn` if a flag condition holds (`Z`, `NZ`, `C`, `NC`, `PO`, `PE`, `P`, `M`). Supports all 8 conditions, unlike `JR`. |
| [`JR e`](jr-e) | PC ← PC + e | Jump unconditionally to a nearby label (−126 to +129 bytes from the instruction). Smaller (2 bytes instead of 3) than `JP`, so prefer it for short branches. |
| [`JR C, e`](jr-c-e) | If C = 1, PC ← PC + e | Jump to a nearby label if the carry flag is set (`1`). Commonly used right after `CP` when `A < value`, or to branch on a carry-flag error. |
| [`JR NC, e`](jr-nc-e) | If C = 0, PC ← PC + e | Jump to a nearby label if the carry flag is clear (`0`). Commonly used right after `CP` when `A ≥ value`. |
| [`JR Z, e`](jr-z-e) | If Z = 1, PC ← PC + e | Jump to a nearby label if the zero flag is set (`1`). Use it after `CP`, `OR A`, `DEC`, or `BIT` when a match or zero occurs. |
| [`JR NZ, e`](jr-nz-e) | If Z = 0, PC ← PC + e | Jump to a nearby label if the zero flag is clear (`0`). The most common way to keep looping until a counter hits 0. |
| [`JP (HL)`](jp-hl-ind) | PC ← HL | Jump straight to the address stored *in* `HL` (not the address stored *at* `HL`, despite the parentheses). Great for jump tables and dynamic dispatch. |
| [`JP (IX)`](jp-ix-ind) | PC ← IX | Jump straight to the address stored in `IX`. Same idea as `JP (HL)` when `IX` holds a routine address. |
| [`JP (IY)`](jp-iy-ind) | PC ← IY | Jump straight to the address stored in `IY`. Rarely used on TI-84+ because `IY` points to OS flags. |
| [`DJNZ, e`](djnz-e) | B ← B − 1; if B ≠ 0, PC ← PC + e | Decrement `B` by 1 and jump to a nearby label if `B` is not 0 yet (leaves flags unchanged). The fastest, cleanest way to write a 1–256 iteration loop. |

## Call and Return

Run reusable subroutines and return to the caller when finished.

- **`CALL` / `RET`:** Jump to a subroutine while saving the return address on the stack (`CALL`), and jump back when done (`RET`). Both have conditional forms (`CALL cc`, `RET cc`).
- **`RETI` / `RETN`:** Special returns for hardware interrupt handlers (on TI-84+, regular `EI` + `RET` is normally used instead).
- **`RST`:** Compact 1-byte `CALL` to one of 8 fixed low-memory vectors (`$00`–`$38`); TI-OS uses `RST $28` for `B_CALL`.

| Instruction | Operation | What it does & when to use it |
| --- | --- | --- |
| [`CALL nn`](call-nn) | (SP − 1) ← PCH, (SP − 2) ← PCL, PC ← nn | Push the return address onto the stack and jump to subroutine `nn`. Use it to run reusable helper routines that end with `RET`. |
| [`CALL cc, nn`](call-cc-nn) | If cc true, push PC and jump to nn | Call subroutine `nn` only if flag condition `cc` is true (`Z`, `NZ`, `C`, `NC`, `PO`, `PE`, `P`, `M`). Saves a separate jump-over-call instruction. |
| [`RET`](ret) | PCL ← (SP), PCH ← (SP+1) | Pop the return address off the stack and resume after the `CALL` (or exit a `.8xp` RAM assembly program back to TI-OS). |
| [`RET cc`](ret-cc) | If cc true, pop PC from stack | Return early from a subroutine only if flag condition `cc` is true. Great for guard clauses like `RET Z` or `RET C`. |
| [`RETI`](reti) | Return from interrupt | Return from a maskable interrupt handler and signal Z80 peripheral chips that the interrupt finished. On TI-84+, plain `EI` + `RET` is normally used instead. |
| [`RETN`](retn) | Return from nonmaskable interrupt | Return from a nonmaskable interrupt (NMI) and restore the prior interrupt-enable state. Not used on TI-83+/84+ hardware (which has no NMI). |
| [`RST p`](rst-p) | Push PC; PC ← p (`00h`–`38h`) | Fast 1-byte `CALL` to one of 8 fixed low-memory addresses (`$00`, `$08`, `$10`, `$18`, `$20`, `$28`, `$30`, `$38`). On TI-84+, `RST $28` is how `B_CALL` invokes TI-OS routines. |

## Input and Output

Talk directly to calculator hardware ports (keypad, monochrome LCD, link port, CPU speed, and memory banking).

- **`IN` / `OUT`:** Read a single byte from a hardware port into a register (`IN`) or send a byte out to a port (`OUT`).
- **`INI` / `INIR` / `IND` / `INDR`:** Read one byte (`INI`/`IND`) or a whole stream of `B` bytes (`INIR`/`INDR`) from port `C` straight into RAM at `(HL)`.
- **`OUTI` / `OTIR` / `OUTD` / `OTDR`:** Send one byte (`OUTI`/`OUTD`) or a whole stream of `B` bytes (`OTIR`/`OTDR`) from RAM at `(HL)` out to port `C`.

| Instruction | Operation | What it does & when to use it |
| --- | --- | --- |
| [`IN A, (n)`](in-a-n-ind) | A ← port(n) | Read a byte from hardware I/O port `n` into `A`. Used on TI-84+ to read the keypad (port `$01`), link port (`$00`), LCD (`$10`/`$11`), or memory bank ports (`$06`/`$07`). |
| [`IN r (C)`](in-r-c-ind) | r ← port(C) | Read a byte from the hardware port numbered in `C` into any register `r` (and update `S`, `Z`, `P/V` flags). Use it when the port number is computed or you want the result in a register other than `A`. |
| [`INI`](ini) | (HL) ← port(C), B ← B − 1, HL ← HL + 1 | Read one byte from port `C` into `(HL)`, advance `HL`, and decrement `B`. Used when streaming bytes from a hardware port into a buffer. |
| [`INIR`](inir) | repeat {(HL) ← port(C), B−−, HL++} while B ≠ 0 | Read `B` bytes in a row from port `C` into memory starting at `HL`. Useful for bulk reads from a fast port (too fast for the monochrome LCD without delays). |
| [`IND`](ind) | (HL) ← port(C), B ← B − 1, HL ← HL − 1 | Read one byte from port `C` into `(HL)`, step `HL` backwards, and decrement `B`. |
| [`INDR`](indr) | repeat {(HL) ← port(C), B−−, HL−−} while B ≠ 0 | Read `B` bytes in a row from port `C` into memory stepping `HL` backwards. |
| [`OUT (n), A`](out-n-ind-a) | port(n) ← A | Send `A` to hardware I/O port `n`. Used on TI-84+ to select keypad rows (port `$01`), send LCD commands/pixels (`$10`/`$11`), switch CPU speed (`$20`), or swap Flash pages (`$06`). |
| [`OUT (C), r`](out-c-ind-r) | port(C) ← r | Send any register `r` to the hardware port numbered in `C`. Handy when sending values without moving them through `A` first. |
| [`OUTI`](outi) | B ← B − 1, port(C) ← (HL), HL ← HL + 1 | Decrement `B`, send the byte at `(HL)` to port `C`, and advance `HL`. Frequently used in tight LCD/buffer-copy loops with a small delay between bytes. |
| [`OTIR`](otir) | repeat {B−−, port(C) ← (HL), HL++} while B ≠ 0 | Send `B` bytes in a row from `(HL)` to port `C`. Fast bulk port write (note: too fast for the monochrome LCD without wait cycles). |
| [`OUTD`](outd) | B ← B − 1, port(C) ← (HL), HL ← HL − 1 | Decrement `B`, send the byte at `(HL)` to port `C`, and step `HL` backwards. |
| [`OTDR`](otdr) | repeat {B−−, port(C) ← (HL), HL−−} while B ≠ 0 | Send `B` bytes in a row from `(HL)` to port `C`, stepping `HL` backwards. |
