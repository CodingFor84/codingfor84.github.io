---
source: z80_cpu_user_manual.pdf
pdfPages: "187-188"
printedPages: "173-174"
section: "DAA"
group: "General-Purpose Arithmetic and CPU Control Groups"
pageCoverage: "187 full; 188 full"
possibleTypos:
  - "@ (Operation prints @ symbol)"
  - "9–0 (DAA table row 1 upper-digit hex range; should be 0–9)"
  - "H: see the DAA instruction table on the previous page. (table has H Before DAA column but no H After DAA column)"
---

# DAA

## Operation

@

## Op Code

`DAA`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

This instruction conditionally adjusts the Accumulator for BCD addition and subtraction operations. For addition (`ADD`, `ADC`, `INC`) or subtraction (`SUB`, `SBC`, `DEC`, `NEG`), the following table indicates the operation being performed:

<table>
  <thead>
    <tr>
      <th>Operation</th>
      <th>C Before DAA</th>
      <th>Hex Value In Upper Digit (Bits 7–4)</th>
      <th>H Before DAA</th>
      <th>Hex Value In Lower Digit (Bits 3–0)</th>
      <th>Number Added To Byte</th>
      <th>C After DAA</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="9">ADD<br>ADC<br>INC</td>
      <td>0</td>
      <td>9–0</td>
      <td>0</td>
      <td>0–9</td>
      <td>00</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0</td>
      <td>0–8</td>
      <td>0</td>
      <td>A–F</td>
      <td>06</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0</td>
      <td>0–9</td>
      <td>1</td>
      <td>0–3</td>
      <td>06</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0</td>
      <td>A–F</td>
      <td>0</td>
      <td>0–9</td>
      <td>60</td>
      <td>1</td>
    </tr>
    <tr>
      <td>0</td>
      <td>9–F</td>
      <td>0</td>
      <td>A–F</td>
      <td>66</td>
      <td>1</td>
    </tr>
    <tr>
      <td>0</td>
      <td>A–F</td>
      <td>1</td>
      <td>0–3</td>
      <td>66</td>
      <td>1</td>
    </tr>
    <tr>
      <td>1</td>
      <td>0–2</td>
      <td>0</td>
      <td>0–9</td>
      <td>60</td>
      <td>1</td>
    </tr>
    <tr>
      <td>1</td>
      <td>0–2</td>
      <td>0</td>
      <td>A–F</td>
      <td>66</td>
      <td>1</td>
    </tr>
    <tr>
      <td>1</td>
      <td>0–3</td>
      <td>1</td>
      <td>0–3</td>
      <td>66</td>
      <td>1</td>
    </tr>
    <tr>
      <td rowspan="4">SUB<br>SBC<br>DEC<br>NEG</td>
      <td>0</td>
      <td>0–9</td>
      <td>0</td>
      <td>0–9</td>
      <td>00</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0</td>
      <td>0–8</td>
      <td>1</td>
      <td>6–F</td>
      <td>FA</td>
      <td>0</td>
    </tr>
    <tr>
      <td>1</td>
      <td>7–F</td>
      <td>0</td>
      <td>0–9</td>
      <td>A0</td>
      <td>1</td>
    </tr>
    <tr>
      <td>1</td>
      <td>6–7</td>
      <td>1</td>
      <td>6–F</td>
      <td>9A</td>
      <td>1</td>
    </tr>
  </tbody>
</table>

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 4 | 1.00 |

## Condition Bits Affected

S is set if most-significant bit of the Accumulator is 1 after an operation; otherwise, it is reset.

Z is set if the Accumulator is 0 after an operation; otherwise, it is reset.

H: see the DAA instruction table on the previous page.

P/V is set if the Accumulator is at even parity after an operation; otherwise, it is reset.

N is not affected.

C: see the DAA instruction table on the previous page.

## Example

An addition operation is performed between 15 (BCD) and 27 (BCD); simple decimal arithmetic provides the following result:

```text
  15
+ 27
----
  42
```

The binary representations are added in the Accumulator according to standard binary arithmetic, as follows:

```text
  0001  0101
+ 0010  0111
------------
  0011  1100    = 3C
```

The sum is ambiguous. The `DAA` instruction adjusts this result so that the correct BCD representation is obtained, as follows:

```text
  0011  1100
+ 0000  0110
------------
  0100  0010    = 42
```
