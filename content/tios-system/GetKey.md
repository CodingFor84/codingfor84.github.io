# GetKey

Keyboard entry routine that will return second keys, alpha keys -- both capital and lower case, the on key, APD, and link communication. Contrast adjustment is also handled by this routine.

When called, this routine scans for keys until one is pressed, or an APD occurs, or the unit is turned off, or link activity is detected.

--|--
Category:            | Keyboard
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | indicOnly, (`IY` + `indicFlags`) = MUST BE RESET, otherwise no key presses <br> will be detected. <br> indicRun, (`IY` + `indicFlags`)  = 1 to show the run indicator while waiting for a <br> key press. <br> `apdAble`, (`IY` + `apdFlags`)     = 1 if APD is enabled <br> = 0 if APD is disabled <br> lwrCaseActive, (`IY` + `appLwrCaseFlag`)  = 1 for the key sequence <br> [alpha] [alpha] to access lower <br> case alpha key presses <br> = 0 for normal alpha key operation
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `ACC` = key code, 0 = ON key <br> See TI83plus.inc file.
    --- Flags:       | onInterrupt, (`IY` + `onFlags`) = 1 if ON key, this should be reset
    --- Others:      | APD: If the auto power down occurs the application will not be notified. Once <br> the unit is turned back on control is returned to the GetKey routine. <br> OFF: If the unit is turned off the application is put away. When the unit is <br> turned back on the home screen will be in control. <br> Link Activity: When link activity is initiated, control is given to the silent link <br> handler. If the communication is from the GRAPH LINK, the <br> application will be shut down in most cases. The only exception is <br> getting screen snap shots, in that case the application is not shut <br> down. After the screen is sent control returns to GetKey.
Registers destroyed: | `DE`, `HL`

If APD is disabled, it should be re-enabled before exiting the application. If lower case is enabled, it should be disabled upon exiting the application.
