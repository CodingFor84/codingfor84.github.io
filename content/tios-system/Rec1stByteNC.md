# Rec1stByteNC

Polls the link port for activity until either a byte is received, the [ON] key is pressed, or an error occurred during communications. The cursor is not turned on for updates.

--|--
Category:            | IO
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | ACC = byte received if one
    --- Flags:       | None
    --- Others:      | Error will be generated if communications fail. An error is also generated if the <br> [ON] key is pressed.
Registers destroyed: | All

APD can occur while waiting for link activity. See Chapter 2 for Error Handlers
and Link Port. See entry points [`Rec1stByte`](Rec1stByte), RecAByte, and [`SendAByte`](SendAByte).

### Example

See Chapter 2.
