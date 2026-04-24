# Find_Parse_Formula

Checks if a list variable has a formula attached to it and parses the formula and stores it back into the list data.

--|--
Category:            | List
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = name of list
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | If no error, then the list values are updated.
Registers destroyed: | All

If no formula is attached, nothing is done to the existing list data.
Any error that occurs during the parsing of the formula will cause an error
screen to be displayed if no error handler is invoked.
If the resulting type from the formula parsing is not a list, this will also generate
an error.
See Error Handlers.
