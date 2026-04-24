# RecAByteIO

Attempts to read a byte of data over the link port.

--|--
Category:            | IO
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | ACC = byte if successful
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

If no link activity is detected within about 1.1 seconds, a system error is
generated. See entry points [`Rec1stByte`](Rec1stByte), [`Rec1stByteNC`](Rec1stByteNC), and [`SendAByte`](SendAByte).

### Example

See Chapter 2.
