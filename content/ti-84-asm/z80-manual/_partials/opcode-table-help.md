Each row is one byte, from **bit 7 (left)** down to **bit 0 (right)**. Split a row into two 4-bit halves to read its hex value (for example, `0111 1000` = `78h`).

- **Prefix bytes:** `CB` (bits/rotates), `DD` (`IX`), `ED` (extended ops), `FD` (`IY`).
- **8-bit register (`r` / `r'`):** `B=000`, `C=001`, `D=010`, `E=011`, `H=100`, `L=101`, `(HL)=110` *(when allowed)*, `A=111`.
- **16-bit pairs:** `dd`/`ss`: `BC=00`, `DE=01`, `HL=10`, `SP=11` · `qq` (`PUSH`/`POP`): `11=AF` · `pp`/`rr`: `10=IX`/`IY`.
- **Conditions (`cc`):** `NZ=000`, `Z=001`, `NC=010`, `C=011`, `PO=100`, `PE=101`, `P=110`, `M=111`.
- **Values & offsets:** `n` = 8-bit number · `nn` = 16-bit little-endian (low byte first) · `b` = bit `0..7` · `d` = signed `IX`/`IY` offset · `e` = signed relative jump (`-128..+127`).
- **Timing:** `M Cycles` = memory/I/O steps · `T States` = clock ticks (TI-84+ runs at 6 MHz normal / 15 MHz fast).

[Full guide: How to Read Z80 Opcode & Register Tables](../reading-opcode-tables)
