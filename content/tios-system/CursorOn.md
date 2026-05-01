# CursorOn

Enables cursor blinking and show the cursor.

--|--
Category:            | Edit
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | `curLock`, (`IY` + `curFlags`) = 1 if cursor is locked disabled, the cursor <br> cannot be turned on to blink. <br> appCurGraphic, (`IY` + `appFlags`) = 1 if the graphic cursor <br> This mode should not be set by an application. <br> appCurWord, (`IY` + `appFlags`) = 1 if a full word cursor <br> This mode should not be set by an application.
    --- Others:      | If a normal edit cursor: <br> (`curRow`), (`curCol`) = cursor location <br> If a graphic cursor: <br> (curGX), (curGY) = center pixel location of cursor <br> (curGStyle) = which graph cursor is active <br> If a full word cursor: <br> These are specific to the current context and entries are made in-line in the <br> cursor blink routine.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | curOn, (`IY` + `curFlags`) = is set <br> `curAble`, (`IY` + `curFlags`) = is set to enable future blinking
    --- Others:      | (curUnder) = character the cursor is covering
Registers destroyed: | All
