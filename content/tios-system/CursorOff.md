# CursorOff

Turns off the cursor if it is turned on and disable blinking.

--|--
Category:            | Edit
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | curOn, (`IY` + `curFlags`) = 1 if cursor is currently on. <br> appCurGraphic, (`IY` + `appFlags`) = 1 if the graphic cursor <br> This mode should not be set by an application. <br> appCurWord, (`IY` + `appFlags`) = 1 if a full word cursor <br> This mode should not be set by an application.
    --- Others:      | If a normal edit cursor: <br> (`curRow`), (`curCol`) = cursor location <br> (curUnder) = character the cursor is covering <br> If a graphic cursor: <br> (curGX), (curGY) = center pixel location of cursor <br> (curGStyle) = which graph cursor is active <br> If a full word cursor: <br> These are specific to the current context and entries are made in-line in the <br> cursor blink routine.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | curOn, (`IY` + `curFlags`) = is reset <br> `curAble`, (`IY` + `curFlags`) = is reset to disable future blinking
    --- Others:      | None
Registers destroyed: | All
