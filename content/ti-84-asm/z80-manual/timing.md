---
source: z80_cpu_user_manual.pdf
pdfPages: "21-31"
printedPages: "7-17"
section: Timing
pageCoverage: "21 from heading Timing; 22 full; 23 full; 24 full; 25 full; 26 full; 27 full; 28 full; 29 full; 30 full; 31 until heading Interrupt Response"
possibleTypos:
  - "WAIT lacks overbars on PDF 21 prose (the WAIT signal, the WAIT line) while WAIT is overlined on PDF 23–24"
  - "Figure 5 (PDF 23), Figure 6 (PDF 24), Figure 7 (PDF 25), Figure 8 (PDF 26), Figure 9 (PDF 27), Figure 10 (PDF 28), Figure 11 (PDF 29), Figure 12 (PDF 29), Figure 14 (PDF 30), and Figure 15 (PDF 31) show CLK with an overbar; Figure 4 (PDF 22) and Figure 13 (PDF 30) show CLK without an overbar"
  - "for almost any type of semiconductor memory type is met (PDF 23; repeated word 'type' and subject-verb mismatch)"
  - "Figure 6 (PDF 24) omits the T1 label above the first clock cycle of the Memory Read Cycle"
  - "Figure 8 (PDF 26) prints 'WR. IORQ,' with a period instead of a comma after WR"
  - "an NOP instruction (PDF 28; indefinite article 'an' before NOP)"
  - "Figure 11 (PDF 29) labels the bottom signal line 'RD or NMI' with overbars (RD appears to be a typo for INT)"
  - "An interrupt signal (either NMI or ANT) or a RESET signal (PDF 30; 'ANT' without overbar instead of overlined INT)"
  - "Figure 15 (PDF 31) labels the two wait states 'TWA' while prose and Figure 9 use 'TW'"
---

## Timing

The Z80 CPU executes instructions by stepping through a precise set of basic operations. These operations include:

- Memory read or write
- I/O device read or write
- Interrupt acknowledge

All instructions are a series of basic operations. Each of these operations can take from three to six clock periods to complete, or they can be lengthened to synchronize the CPU to the speed of external devices. These clock periods are referred to as time (T) cycles, and the operations are referred to as machine (M) cycles. Figure 4 shows how a typical instruction is a series of specific M and T cycles. In Figure 4, this instruction consists of the three machine cycles M1, M2, and M3. The first machine cycle of any instruction is a fetch cycle that is four, five, or six T cycles long (unless lengthened by the WAIT signal, which is described in the next section). The fetch cycle (M1) is used to fetch the op code of the next instruction to be executed. Subsequent machine cycles move data between the CPU and memory or I/O devices, and they can feature anywhere from three to five T cycles (again, they can be lengthened by wait states to synchronize external devices to the CPU). The following paragraphs describe the timing which occurs within any of the basic machine cycles.

During T2 and every subsequent automatic WAIT state (TW), the CPU samples the WAIT line with the falling edge of the clock. If the WAIT line is active at this time, another WAIT state is entered during the following cycle. Using this technique, the read can be lengthened to match the access time of any type of memory device. See the [Input or Output Cycles](#input-or-output-cycles) section to learn more about the automatic WAIT state.

![Basic CPU Timing Example diagram showing CLK waveform with T1, T2, T3 cycles grouped into Machine Cycles M1 (Opcode Fetch), M2 (Memory Read), and M3 (Memory Write), spanning one Instruction Cycle](images/fig-4.svg)

Figure 4. Basic CPU Timing Example {.caption}

### Instruction Fetch

Figure 5 depicts the timing during an M1 (op code fetch) cycle. The Program Counter is placed on the address bus at the beginning of the M1 cycle. One half clock cycle later, the [MREQ]{.overline} signal goes active. At this time, the address to memory has had time to stabilize so that the falling edge of [MREQ]{.overline} can be used directly as a chip enable clock to dynamic memories. The [RD]{.overline} line also goes active to indicate that the memory read data should be enabled onto the CPU data bus. The CPU samples the data from the memory space on the data bus with the rising edge of the clock of state T3, and this same edge is used by the CPU to turn off the [RD]{.overline} and [MREQ]{.overline} signals. As a result, the data is sampled by the CPU before the [RD]{.overline} signal becomes inactive. Clock states T3 and T4 of a fetch cycle are used to refresh dynamic memories. The CPU uses this time to decode and execute the fetched instruction so that no other concurrent operation can be performed.

During T3 and T4, the lower seven bits of the address bus contain a memory refresh address and the [RFSH]{.overline} signal becomes active, indicating that a refresh read of all dynamic memories must be performed. To prevent data from different memory segments from being gated onto the data bus, an [RD]{.overline} signal is not generated during this refresh period. The [MREQ]{.overline} signal during this refresh period should be used to perform a refresh read of all memory elements. The refresh signal cannot be used by itself, because the refresh address is only guaranteed to be stable during the [MREQ]{.overline} period.

![Instruction Op Code Fetch timing diagram for an M1 cycle across T1 through T4 and next T1 showing CLK, A15–A0 (PC, Refresh Address), MREQ, RD, WAIT, M1, D7–D0 (IN), and RFSH](images/fig-5.svg)

Figure 5. Instruction Op Code Fetch {.caption}

### Memory Read Or Write

Figure 6 shows the timing of memory read or write cycles other than an op code fetch cycle. These cycles are generally three clock periods long unless wait states are requested by memory through the [WAIT]{.overline} signal. The [MREQ]{.overline} signal and the [RD]{.overline} signal are used the same way as in a fetch cycle. In a memory write cycle, the [MREQ]{.overline} also becomes active when the address bus is stable so that it can be used directly as a chip enable for dynamic memories. The [WR]{.overline} line is active when the data on the data bus is stable so that it can be used directly as a R/W pulse to virtually any type of semiconductor memory. Furthermore, the [WR]{.overline} signal goes inactive one-half T state before the address and data bus contents are changed so that the overlap requirements for almost any type of semiconductor memory type is met.

![Memory Read or Write Cycle timing diagram showing Memory Read Cycle and Memory Write Cycle with CLK, A15–A0 (Memory Address), MREQ, RD, WR, D7–D0 (In, Data Out), and WAIT](images/fig-6.svg)

Figure 6. Memory Read or Write Cycle {.caption}

### Input or Output Cycles

Figure 7 shows an I/O read or I/O write operation. During I/O operations, a single wait state is automatically inserted. The reason for this single wait state insertion is that during I/O operations, the period from when the [IORQ]{.overline} signal goes active until the CPU must sample the [WAIT]{.overline} line is short. Without this extra state, sufficient time does not exist for an I/O port to decode its address and activate the [WAIT]{.overline} line if a wait is required. Additionally, without this wait state, it is difficult to design MOS I/O devices that can operate at full CPU speed. During this wait state period, the [WAIT]{.overline} request signal is sampled.

During a read I/O operation, the [RD]{.overline} line is used to enable the addressed port onto the data bus, just as in the case of a memory read. The [WR]{.overline} line is used as a clock to the I/O port for write operations.

![Input or Output Cycles timing diagram across T1, T2, TW*, T3, and T1 showing CLK, A15–A0 (Port Address), IORQ, RD and D7–D0 (In) for Read Cycle, WAIT, and WR and D7–D0 (Out) for Write Cycle](images/fig-7.svg)

Figure 7. Input or Output Cycles {.caption}

::: info Note:
\*In Figure 7, TW is an automatically-inserted WAIT state.
:::

### Bus Request/Acknowledge Cycle

Figure 8 shows the timing for a Bus Request/Acknowledge cycle. The [BUSREQ]{.overline} signal is sampled by the CPU with the rising edge of the most recent clock period of any machine cycle. If the [BUSREQ]{.overline} signal is active, the CPU sets its address, data, and tristate control signals to the high-impedance state with the rising edge of the next clock pulse. At that time, any external device can control the buses to transfer data between memory and I/O devices. (This operation is generally known as Direct Memory Access [DMA] using cycle stealing.) The maximum time for the CPU to respond to a bus request is the length of a machine cycle and the external controller can maintain control of the bus for as many clock cycles as is required. If long DMA cycles are used, and dynamic memories are used, the external controller also performs the refresh function. This situation only occurs if large blocks of data are transferred under DMA control. During a bus request cycle, the CPU cannot be interrupted by either an [NMI]{.overline} or an [INT]{.overline} signal.

![Bus Request/Acknowledge Cycle timing diagram showing Any M Cycle and Bus Available Status across Last T State, Tx, Tx, Tx, and T1 with CLK, BUSREQ (Sample arrows), BUSACK, A15–A0, D7–D0, and MREQ/RD/WR/IORQ/RFSH (Floating)](images/fig-8.svg)

Figure 8. Bus Request/Acknowledge Cycle {.caption}

### Interrupt Request/Acknowledge Cycle

Figure 9 shows the timing associated with an interrupt cycle. The CPU samples the interrupt signal ([INT]{.overline}) with the rising edge of the final clock at the end of any instruction. The signal is not accepted if the internal CPU software controlled interrupt enable flip-flop is not set or if the [BUSREQ]{.overline} signal is active. When the signal is accepted, a special M1 cycle is generated. During this special M1 cycle, the [IORQ]{.overline} signal becomes active (instead of the normal [MREQ]{.overline}) to indicate that the interrupting device can place an 8-bit vector on the data bus. Two wait states are automatically added to this cycle. These states are added so that a ripple priority interrupt scheme can be easily implemented. The two wait states allow sufficient time for the ripple signals to stabilize and identify which I/O device must insert the response vector. Refer to the [Interrupt Response](interrupt-response) section to learn more about how the interrupt response vector is utilized by the CPU.

![Interrupt Request/Acknowledge Cycle timing diagram showing Last M Cycle of Instruction and M1 across Last T State, T1, T2, TW*, TW*, and T3 with CLK, INT, A15–A0 (PC, Refresh), M1, MREQ, IORQ, D7–D0 (In), WAIT, and RD](images/fig-9.svg)

Figure 9. Interrupt Request/Acknowledge Cycle {.caption}

### Nonmaskable Interrupt Response

Figure 10 shows the request/acknowledge cycle for the nonmaskable interrupt. This signal is sampled at the same time as the interrupt line, but this line takes priority over the normal interrupt and it cannot be disabled under software control. Its usual function is to provide immediate response to important signals such as an impending power failure. The CPU response to a nonmaskable interrupt is similar to a normal memory read operation. The only difference is that the contents of the data bus are ignored while the processor automatically stores the Program Counter in the external stack and jumps to address `0066h`. The service routine for the nonmaskable interrupt must begin at this location if this interrupt is used.

![Nonmaskable Interrupt Request Operation timing diagram showing Last M Cycle and M1 across Last T State, T1, T2, T3, T4, and T1 with CLK, NMI, A15–A0 (PC, Refresh), M1, MREQ, RD, and RFSH](images/fig-10.svg)

Figure 10. Nonmaskable Interrupt Request Operation {.caption}

### HALT Exit

When a software HALT instruction is executed, the CPU executes NOPs until an interrupt is received (either a nonmaskable or a maskable interrupt while the interrupt flip-flop is enabled). The two interrupt lines are sampled with the rising clock edge during each T4 state as depicted in Figure 11. If a nonmaskable interrupt is received or a maskable interrupt is received and the interrupt enable flip-flop is set, then the HALT state is exited on the next rising clock edge. The following cycle is an interrupt acknowledge cycle corresponding to the type of interrupt that was received. If both are received at this time, then the nonmaskable interrupt is acknowledged because it is the highest priority. The purpose of executing NOP instructions while in the HALT state is to keep the memory refresh signals active. Each cycle in the HALT state is a normal M1 (fetch) cycle except that the data received from the memory is ignored and an NOP instruction is forced internally to the CPU. The HALT acknowledge signal is active during this time indicating that the processor is in the HALT state.

![HALT Exit timing diagram showing M1 cycles across T4, T1, T2, T3, T4, T1, and T2 with CLK, HALT, and RD or NMI](images/fig-11.svg)

Figure 11. HALT Exit {.caption}

::: info Note:
The HALT instruction is repeated during the memory cycle shown in Figure 11.
:::

### Power-Down Acknowledge Cycle

When the clock input to the Z80 CPU is stopped at either a High or Low level, the Z80 CPU stops its operation and maintains all registers and control signals. However, ICC2 (standby supply current) is guaranteed only when the system clock is stopped at a Low level during T4 of the machine cycle following the execution of the HALT instruction. The timing diagram for the power-down function (when implemented with the HALT instruction) is shown in Figure 12.

![Power-Down Acknowledge timing diagram across T1, T2, T3, T4, T1, T2, T3, and T4 showing CLK, M1, and HALT entering the stopped state](images/fig-12.svg)

Figure 12. Power-Down Acknowledge {.caption}

### Power-Down Release Cycle

The system clock must be supplied to the Z80 CPU to release the power-down state. When the system clock is supplied to the CLK input, the Z80 CPU restarts operations from the point at which the power-down state was implemented. The timing diagrams for the release from power-down mode are featured in Figures 13 through 15. When the HALT instruction is executed to enter the power-down state, the Z80 CPU also enters the HALT state. An interrupt signal (either [NMI]{.overline} or ANT) or a [RESET]{.overline} signal must be applied to the CPU after the system clock is supplied to release the power-down state.

![Power-Down Release Cycle, #1 of 3 timing diagram showing CLK, NMI, M1, and HALT across T1, T2, T3, T4, and T1](images/fig-13.svg)

Figure 13. Power-Down Release Cycle, #1 of 3 {.caption}

![Power-Down Release Cycle, #2 of 3 timing diagram showing CLK, RESET, M1, and HALT across T1, T2, T3, and T4](images/fig-14.svg)

Figure 14. Power-Down Release Cycle, #2 of 3 {.caption}

![Power-Down Release Cycle, #3 of 3 timing diagram showing CLK, INT, M1, and HALT across T1, T2, T3, T4, T1, T2, TWA, and TWA](images/fig-15.svg)

Figure 15. Power-Down Release Cycle, #3 of 3 {.caption}
