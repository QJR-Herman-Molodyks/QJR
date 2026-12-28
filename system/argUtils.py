
from QJRtools.QJRboolUtils import switch

def detect_all_args(conhost: str):
    args = []
    current_arg = []

    quoted_arg = False
    arg_started = False
    in_quotes = False

    def convert_arg(value: str, quoted: bool):
        if quoted:
            return value

        try:
            return int(value)
        except ValueError:
            pass

        try:
            return float(value)
        except ValueError:
            pass

        return value

    for c in conhost:
        if c == '"':
            in_quotes = not in_quotes
            arg_started = True
            quoted_arg = True

        elif c.isspace() and not in_quotes:
            if arg_started:
                args.append(convert_arg("".join(current_arg), quoted_arg))

                current_arg = []
                arg_started = False
                quoted_arg = False

        else:
            current_arg.append(c)
            arg_started = True

    if in_quotes:
        print("\033[33mQuote wasn't closed!\033[0m")

    if arg_started:
        args.append(convert_arg("".join(current_arg), quoted_arg))

    return args


def detect_2_args_with_scopes(conhost: str):
    for c in conhost:
        if c == " ":
            end_cmd = conhost.index(c)
            break

    rest = conhost[end_cmd:].strip()

    quote_index = []

    for index, char in enumerate(rest):
        if char == '"':
            quote_index.append(index)

    if len(quote_index) == 4:
        arg_1 = rest[quote_index[0]+1:quote_index[1]]
        arg_2 = rest[quote_index[2]+1:quote_index[3]]
    else:
        raise ValueError(f"Wrong usage! We have {len(quote_index)} double quotes instead of 4!!!")

    return [arg_1, arg_2]

def detect_1_arg_with_scopes(conhost: str):
    is_started = False
    arg = []
    for c in conhost:
        if c == '"' and not is_started:
            is_started = True
        elif c == '"' and is_started:
            break
        else:
            if is_started:
                arg.append(c)



    return "".join(arg)


# testing

if __name__ == "__main__":
    # print(detect_2_args_with_scopes('move "something" "something"'))
    # print(detect_1_arg_with_scopes('move "something _" "something"'))
    print(detect_all_args('replace "file.txt" "A" "B" 3.14 5 "6"'))