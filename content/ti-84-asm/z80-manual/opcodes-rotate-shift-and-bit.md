---
source: z80_cpu_user_manual.pdf
pdfPages: "67-72"
printedPages: "53-58"
section: Rotate and Shift; Bit Manipulation
pageCoverage: "67-71 full; 72 until Jump, Call, and Return"
possibleTypos:
  - "PDF 68, Figure 39 column headers: reads 'F' where 'H' belongs and 'lY+d' (lowercase 'l') where 'IY+d' belongs"
  - "PDF 68, Figure 39 row 1 label: reads 'RCL' where 'RLC' belongs"
  - "PDF 68, Figure 39 RRC row, column E: reads 'CB 06' where 'CB 0B' belongs"
  - "PDF 68, Figure 39 SRL row: bottom two cells in column (HL) ('ED 6F' for RLD and 'ED 67' for RRD) sit under an unlabelled extension of the SRL row"
  - "PDF 68, Figure 39 right-side diagram: 'Shift Left Logical' is omitted; diagram shows 'Rotate Left Circular', 'Rotate Right Circular', 'Rotate Left', 'Rotate Right', 'Shift Left Arithmetic', 'Shift Right Arithmetic', 'Shift Right Logical', 'Rotate Digit Left', and 'Rotate Digit Right'"
  - "PDF 69–71, Table 14 column header: reads '8' where 'B' belongs"
  - "PDF 69–71, Table 14 opcode prefix: nearly every 'CB' prefix is printed as 'C8' (with isolated 'CS', 'C6', and '08' OCR artifacts)"
  - "PDF 69, Table 14 Test Bit: bit 1 col E '48' (should be '4B'), bit 3 col (IX+d)/(IY+d) '46' (should be '5E'), bit 5 col E '68' (should be '6B')"
  - "PDF 70, Table 14 Test Bit (cont'd.): bit 7 col E '78' (should be '7B'), col L 'CS 7D' (should be 'CB 7D'), col (IX+d)/(IY+d) '46' (should be '7E'), col (IY+d) prefix 'DD' (should be 'FD')"
  - "PDF 70–71, Table 14 row group label: reads 'Rest Bit RES' where 'Reset Bit RES' belongs"
  - "PDF 70, Table 14 Rest Bit RES: bit 1 col E '88' (should be '8B'); bit 2 col C 'CS 91' (should be 'CB 91'); bit 3 col E 'CS 98' (should be 'CB 9B'), col H '90' (should be '9C'), col L '90' (should be '9D'); bit 4 col 8 'AO' (should be 'A0'), col C 'AI' (should be 'A1'), col E 'C6 A3' (should be 'CB A3'); bit 5 col E '08 AB' (should be 'CB AB'); bit 6 col D '82' (should be 'B2')"
  - "PDF 71, Table 14 Rest Bit RES (cont'd.): bit 7 col C '89' (should be 'B9'), col D '8A' (should be 'BA'), col E 'B8' (should be 'BB'), col H '8C' (should be 'BC'), col (HL) '9E' (should be 'BE'), col (IY+d) prefix 'DD' (should be 'FD')"
  - "PDF 71, Table 14 Set Bit SET: bit 1 col E 'C8' (should be 'CB'); bit 2 col 8 'DO' (should be 'D0'), col L 'DS' (should be 'D5'); bit 3 col C '09' (should be 'D9'), col E 'DS' (should be 'DB'); bit 6 col 8 'FO' (should be 'F0'), col L 'FS' (should be 'F5')"
---

## Rotate and Shift

A major feature of the Z80 CPU is to rotate or shift data in the Accumulator, any general-purpose register, or any memory location. All of the Rotate and Shift op codes are depicted in Figure 39. Also included in the Z80 CPU are arithmetic and logical shift operations. These operations are useful in a wide range of applications including integer multiplication and division. Two BCD digit rotate instructions (RRD and RLD) allow a digit in the Accumulator to be rotated with the two digits in a memory location pointed to by register pair HL. These instructions allow for efficient BCD arithmetic.

![Figure 39. Rotates and Shifts](images/fig-39.svg)

Figure 39. Rotates and Shifts {.caption}

::: info Note:
See the [Rotate and Shift Group](instructions/#rotate-and-shift-group) instruction cards.
:::

## Bit Manipulation

The ability to set, reset, and test individual bits in a register or memory location is required in almost every program. These bits can be flags in a general-purpose software routine, indications of external control conditions, or data packed into memory locations, making memory utilization more efficient.

With a single instruction, the Z80 CPU can set, reset, or test any bit in the Accumulator, in any general-purpose register, or in any memory location. Table 14 lists the 240 instructions that are available for this purpose.

| | | Register Addressing ||||||| Register Indirect | Indexed ||
| | Bit | A | 8 | C | D | E | H | L | (HL) | (IX+d) | (IY+d) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Test Bit | 0 | C8<br>47 | C8<br>40 | C8<br>41 | C8<br>42 | C8<br>43 | C8<br>44 | C8<br>45 | C8<br>46 | DD<br>C8<br>d<br>46 | FD<br>C8<br>d<br>46 |
| | 1 | C8<br>4F | C8<br>48 | C8<br>49 | C8<br>4A | C8<br>48 | C8<br>4C | C8<br>4D | C8<br>4E | DD<br>C8<br>d<br>4E | FD<br>C8<br>d<br>4E |
| | 2 | C8<br>57 | C8<br>50 | C8<br>51 | C8<br>52 | C8<br>53 | C8<br>54 | C8<br>55 | C8<br>56 | DD<br>C8<br>d<br>56 | FD<br>C8<br>d<br>56 |
| | 3 | C8<br>5F | C8<br>58 | C8<br>59 | C8<br>5A | C8<br>5B | C8<br>5C | C8<br>5D | C8<br>5E | DD<br>C8<br>d<br>46 | FD<br>C8<br>d<br>46 |
| | 4 | C8<br>67 | C8<br>60 | C8<br>61 | C8<br>62 | C8<br>63 | C8<br>64 | C8<br>65 | C8<br>66 | DD<br>C8<br>d<br>66 | FD<br>C8<br>d<br>66 |
| | 5 | C8<br>6F | C8<br>68 | C8<br>69 | C8<br>6A | C8<br>68 | C8<br>6C | C8<br>6D | C8<br>6E | DD<br>C8<br>d<br>6E | FD<br>C8<br>d<br>6E |
| | 6 | C8<br>77 | C8<br>70 | C8<br>71 | C8<br>72 | C8<br>73 | C8<br>74 | C8<br>75 | C8<br>76 | DD<br>C8<br>d<br>76 | FD<br>C8<br>d<br>76 |
| | 7 | C8<br>7F | C8<br>78 | C8<br>79 | C8<br>7A | C8<br>78 | C8<br>7C | CS<br>7D | C8<br>7E | DD<br>C8<br>d<br>46 | DD<br>C8<br>d<br>46 |
| Rest Bit<br>RES | 0 | C8<br>87 | C8<br>80 | C8<br>81 | C8<br>82 | C8<br>83 | C8<br>84 | C8<br>85 | C8<br>86 | DD<br>C8<br>d<br>86 | FD<br>C8<br>d<br>86 |
| | 1 | C8<br>8F | C8<br>88 | C8<br>89 | C8<br>8A | C8<br>88 | C8<br>8C | C8<br>8D | C8<br>8E | DD<br>C8<br>d<br>8E | FD<br>C8<br>d<br>8E |
| | 2 | C8<br>97 | C8<br>90 | CS<br>91 | C8<br>92 | C8<br>93 | C8<br>94 | C8<br>95 | C8<br>96 | DD<br>C8<br>d<br>96 | FD<br>C8<br>d<br>96 |
| | 3 | C8<br>9F | C8<br>98 | C8<br>99 | C8<br>9A | CS<br>98 | C8<br>90 | C8<br>90 | C8<br>9E | DD<br>C8<br>d<br>9E | FD<br>C8<br>d<br>9E |
| | 4 | C8<br>A7 | C8<br>AO | C8<br>AI | C8<br>A2 | C6<br>A3 | C8<br>A4 | C8<br>A5 | C8<br>A6 | DD<br>C8<br>d<br>A6 | FD<br>C8<br>d<br>A6 |
| | 5 | C8<br>AF | C8<br>A8 | C8<br>A9 | C8<br>AA | 08<br>AB | C8<br>AC | C8<br>AD | C8<br>AE | DD<br>C8<br>d<br>AE | FD<br>C8<br>d<br>AE |
| | 6 | C8<br>B7 | C8<br>B0 | C8<br>B1 | C8<br>82 | C8<br>B3 | C8<br>B4 | C8<br>B5 | C8<br>B6 | DD<br>C8<br>d<br>B6 | FD<br>C8<br>d<br>B6 |
| | 7 | C8<br>BF | C8<br>B8 | C8<br>89 | C8<br>8A | C8<br>B8 | C8<br>8C | C8<br>BD | C8<br>9E | DD<br>C8<br>d<br>BE | DD<br>C8<br>d<br>BE |
| Set Bit<br>SET | 0 | C8<br>C7 | C8<br>C0 | C8<br>C1 | C8<br>C2 | C8<br>C3 | C8<br>C4 | C8<br>C5 | C8<br>C6 | DD<br>C8<br>d<br>C6 | FD<br>C8<br>d<br>C6 |
| | 1 | C8<br>CF | C8<br>C8 | C8<br>C9 | C8<br>CA | C8<br>C8 | C8<br>CC | C8<br>CD | C8<br>CE | DD<br>C8<br>d<br>CE | FD<br>C8<br>d<br>CE |
| | 2 | C8<br>D7 | C8<br>DO | C8<br>D1 | C8<br>D2 | C8<br>D3 | C8<br>D4 | C8<br>DS | C8<br>D6 | DD<br>C8<br>d<br>D6 | FD<br>C8<br>d<br>D6 |
| | 3 | C8<br>DF | C8<br>D8 | C8<br>09 | C8<br>DA | C8<br>DS | C8<br>DC | C8<br>DD | C8<br>DE | DD<br>C8<br>d<br>DE | FD<br>C8<br>d<br>DE |
| | 4 | C8<br>E7 | C8<br>E0 | C8<br>E1 | C8<br>E2 | C8<br>E3 | C8<br>E4 | C8<br>E5 | C8<br>E6 | DD<br>C8<br>d<br>E6 | FD<br>C8<br>d<br>E6 |
| | 5 | C8<br>EF | C8<br>E8 | C8<br>E9 | C8<br>EA | C8<br>EB | C8<br>EC | C8<br>ED | C8<br>EE | DD<br>C8<br>d<br>EE | FD<br>C8<br>d<br>EE |
| | 6 | C8<br>F7 | C8<br>FO | C8<br>F1 | C8<br>F2 | C8<br>F3 | C8<br>F4 | C8<br>FS | C8<br>F6 | DD<br>C8<br>d<br>F6 | FD<br>C8<br>d<br>F6 |
| | 7 | C8<br>FF | C8<br>F8 | C8<br>F9 | C8<br>FA | C8<br>FB | C8<br>FC | C8<br>FD | C8<br>FE | DD<br>C8<br>d<br>FE | FD<br>C8<br>d<br>FE |
[Table 14. Bit Manipulation Group]

Register addressing can specify the Accumulator or any general-purpose register on which an operation is to be performed. Register Indirect and Indexed addressing are available for operations at external memory locations. Bit test operations set the Zero flag (Z) if the tested bit is a 0.

::: info Note:
See the [Bit Set, Reset, and Test Group](instructions/#bit-set-reset-and-test-group) instruction cards.
:::
