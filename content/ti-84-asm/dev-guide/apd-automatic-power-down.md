---
title: APD (Automatic Power Down)
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "102-103"
printedPages: "92-93"
section: APD (Automatic Power Down)
pageCoverage: "102 from heading APD (Automatic Power Down); 103 until heading Link Port"
flags:
  - "PDF 102 body starts at APD™ (Automatic Power Down™); no Run Indicator leftover on this page"
  - "PDF 103 leftover Link Port omitted; no APD body above that heading"
  - "dump_table_grid found no boxed tables on 102-103 (header/footer rules only)"
  - "Symbol-font bullets written as Markdown -"
  - "Nested Times-Roman en-dash items written as nested Markdown -"
  - "Extra Distiller spaces after TI-83 Plus stripped"
  - "™ glyph is four overlaid  in XML; shipped as one ™"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
  - "config.ts sidebar not updated (explicit instruction)"
possibleTypos:
  - "each have a specific situation"
  - "This method of disabling the APD is a global"
---

# APD™ (Automatic Power Down™)

Applications have the choice of allowing the APD feature of the TI-83 Plus to be active or not. APD is implemented to preserve battery life by turning the calculator off after about four minutes of inactivity. Unless an application’s functionality absolutely requires that APD be disabled, it should be left active.

### How does APD™ work?

Under normal system operation, the APD counter is reset after each key press. If no key press is made in approximately four minutes, the calculator powers down.

Similar to the run indicator, the APD counter is updated by the interrupt handler; therefore, interrupts must be enabled. When the APD counter is exhausted, the calculator turns off. The interrupt handler routine is not exited.

::: info TI-84+ / TI-84+ SE note
APD works the same way on the monochrome TI-84+ and TI-84+ SE. In addition to the standard interrupt timer that drives APD, those models also include three programmable crystal timers and a Real-Time Clock (RTC) for precise timing.
:::

The application is not notified that the calculator has been turned off. The contents of the screen are saved in the 768 bytes of RAM located at **`saveSScreen`**, which is a bit image representation of the screen.

When the calculator is turned back on, the screen is restored and the interrupt handler is exited. Execution resumes at the location of the last interrupt before the calculator is powered down. Applications should not be affected by this event in any way.

- **Resetting the APD counter**

  This routine will reset the APD counter.

  ```asm
      B_CALL  ApdSetup
  ```

  The **`GetKey`** routine will make a call to this routine upon entry.

- **Disabling APD™**

  There are two ways to disable APD and each have a specific situation in which they should be used.

  - Disable APD when calling the `GetKey` routine.

    ```asm
        B_CALL  DisableApd
    ```

    This method of disabling the APD is a global, and will stay in effect after an application exits. Applications need to re-enable the APD before exiting.

    ```asm
        B_CALL  EnableApd
    ```

  - Disable APD while executing outside of the **`GetKey`** routine.

    ```asm
        RES     apdRunning,(IY+apdFlags)
    ```

    APD will be disabled until this flag is set, or the **`GetKey`** routine is called.
