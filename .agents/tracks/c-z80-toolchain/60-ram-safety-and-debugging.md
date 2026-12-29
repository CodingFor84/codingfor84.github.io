# Ticket 60: RAM Management (Stack & Heap), Safe C Guidelines & `ti84emu` Debugging/Logging

- **Status:** `resolved`
- **Type:** `research`
- **Review:** `auto`
- **Track:** `c-z80-toolchain`

## Goal

Empirically test and document safe RAM management (stack & heap), crash-safety guidelines, and `ti84emu` debugging/logging workflows for C on monochrome TI-84+.

## Outcome

- Completed live in `ti84emu` on OS `2.55MP`; full verified findings and debug-log recipes saved in `.agents/tracks/c-z80-toolchain/scratch/03-ram-safety-and-debugging.md`.
- **Key findings:** `z88dk +ti83p` keeps TI-OS hardware stack (`~335–345 B` free at `main()`), occupies `statVars` (`$8A3A`–`$8C4C`) with its IM2 table (`$8B00`–`$8C00`), and Flash Apps place BSS at `appBackUpScreen` (`$9872`). TI-OS `2.55MP` overwrites `saveSScreen` (`$86EC`) on exit (`...........Done.`), so post-exit RAM inspection in `.8xp` programs should target `appBackUpScreen` (`$9872`). Pass `-Cs--reserve-regs-iy` with `zsdcc`.
