def validateInput(inp: str, t: function) -> tuple[bool, str | any, str | None]:
    # standard try catch using `t` as a validator.
    # kind of like pydantic
    try:
        # try parsing it with the "parsing" / validation function
        temp = t(inp)
        # if it hasn't errored by here we can return the value.
        return (True, temp, None)
    except (ValueError, TypeError) as e:
        # Error, return the error string and the input since parsing failed.
        return (False, inp, str(e))

def collectInput(prompt: str, t: function) -> any:
    # input loop. loop until user gives a valid input
    # according to the rules set by the validator.
    while True:
        # get the users input
        inp = input(prompt)
        # match on validate input
        match validateInput(inp,t):
            # If true, return the value of out
            case (True, out, _):
                return out
            # if false loop back
            case (False, out, e):
                print(e)
                continue