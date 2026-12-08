from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode)
parser.parse()

lines = parser.get_input_lines()


seed = lines[0].split(": ")[-1]
password_start_pos = int(lines[1].split(": ")[-1])
password_len = int(lines[2].split(": ")[-1])

current_string = seed

found_password = ""

for i in range(password_start_pos + password_len):
    if len(current_string) >= password_start_pos + password_len:
        found_password = current_string[password_start_pos-1: password_start_pos - 1 + password_len]
        break

    current_string = current_string + current_string[i:i+i+1][::-1]
    # print(current_string)


print(current_string)
print(found_password)
