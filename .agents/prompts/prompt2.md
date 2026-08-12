If at any point you think you might be likely to hit context window limits or any other limit, please pause at a suitable point and ask me if you want to continue before proceeding. You can use the `askQuestions` tool to do this.

I want to you update the conversion script that loads `83psysroutines.txt` with the following changes:

1. First convert all the source material in `83psysroutines.txt` to separate files in RAW text form, with NO changes to the content. Place these in `/source-material/tios-system-raw/[routine-name].txt`.

2. Then perform the conversion from the RAW files to the final form, and place these in `/content/tios-system/[routine-name].md` as per previous convention. This will allow easier comparison between the original and final forms, and also allow us to keep the original content for reference.

3. Adjust the code snippets to NOT remove all the leading spaces - only the unnecessary ones. There should still be some indentation applied. Here is an example of how the code snippet should look after conversion:

    - Code labels are aligned to the leftmost column.
    - Instructions are indented by 4 spaces.
    - Comments are all aligned to the same column (choose a column that works well for the longest instruction in the routine, plus at least 2 spaces for padding)

```asm
    B_CALL IsEditEmpty       ; is edit buffer empty?
    JR     NZ, NotEmpty      ; no
    B_CALL CloseEditBuf      ; close & delete buffer
                             ; without parsing
    RET

NotEmpty:
    B_CALL CloseEditBufNoR   ; close but do not delete
    CALL   AtName            ; Name of edit buffer
    B_CALL ParseInp          ; parse. result -> OP1
                             ; store result
    B_CALL ReleaseBuffer     ; throw away edit buffer.
    RET

AtName:
    LD     HL, `@'
    LD     A, EquObj
    LD     (OP1), A
    LD     (OP1+1), HL
    XOR    A
    LD     (OP1+3), A
    RET
```

4. Watch out for cases where code samples are intermingled with prose. See `KeyToString`, `CloseEditBufNoR`, `VPutSN`, `VPutS`, etc. You do not have to perfectly handle every edge case, as we will do some manual review later, but avoid corrupting the code samples as much as possible.

5. Ensure all references to other system functions are hyperlinked like `[FunctionName](FunctionName)` - but not inside code blocks.

Then re-run the conversion script and verify output. Adjust and re-run as necessary to ensure the above requirements are met.