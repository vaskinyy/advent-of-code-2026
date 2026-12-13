from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode, strip=False)
parser.parse()

lines = parser.get_input_lines()

acc = 2026
for line in lines:
    if "if" in line:
        line += " else acc"
    exec(line)
print(acc)
