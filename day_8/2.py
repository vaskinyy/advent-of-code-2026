from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode)
parser.parse()

lines = parser.get_input_lines()


seed = lines[0].split(": ")[-1]
password_start_pos = int(lines[1].split(": ")[-1]) + 100000000000000
# password_start_pos = int(lines[1].split(": ")[-1])
password_len = int(lines[2].split(": ")[-1])


current_string_len = len(seed)

found_password = ""

step = 0
string_len = 0

for i in range(password_start_pos + password_len):
    if current_string_len >= password_start_pos + password_len:
        break

    current_string_len = current_string_len + i + 1

    step = i+1
    string_len = current_string_len

print(string_len, step)

items = []

for k1 in range(password_start_pos, password_start_pos + password_len):
    current_pos_1 = k1
    cur_len = string_len 
    cur_step_1 = step 
    while current_pos_1 - 1 >= len(seed):
        while cur_len - cur_step_1 >= current_pos_1:
            cur_len -= cur_step_1
            cur_step_1 -= 1
        prev_len = cur_len - cur_step_1
        offset_0 = current_pos_1 - 1 - prev_len
        reversed_offest_0 = cur_step_1 - offset_0 - 1
        current_pos_1 = cur_step_1 + reversed_offest_0
        cur_step_1 -= 1
        cur_len = prev_len

    items.append(seed[current_pos_1 - 1])

print(''.join(items))






