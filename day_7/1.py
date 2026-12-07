from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode)
parser.parse()

lines = parser.get_input_lines()

operands = dict()

for line in lines:
    elements = line.split(' ')
    left = elements[0]
    if elements[2] == "at":
        operands[left] = ("at", elements[3])
    elif elements[2] == "between":
        operands[left] = ("between", elements[3], elements[5])
    else:
        operands[left] = ("from", elements[2], elements[4])

coords = dict()

for element, operation in operands.items():
    if operation[0] == "at":
        parsed_coords = operation[1].split(',')
        coords[element] = (int(parsed_coords[0]), int(parsed_coords[1]))

stack = ["SHOVEL"]

while stack:
    name = stack.pop()

    operation = operands[name]

    if operation[0] == "at":
        parsed_coords = operation[1].split(',')
        coords[name] = (int(parsed_coords[0]), int(parsed_coords[1]))
    elif operation[0] == "between":
        left = operation[1]
        right = operation[2]
        if left not in coords or right not in coords:
            stack.append(name)
        if left not in coords:
            stack.append(left)
        if right not in coords:
            stack.append(right)
        if left in coords and right in coords:
            x1, y1 = coords[left]
            x2, y2 = coords[right]
            coords[name] = ((x1 + x2) // 2, (y1 + y2) // 2)
    elif operation[0] == "from":
        right = operation[2]
        if right not in coords:
            stack.append(name)
            stack.append(right)
        else:
            parsed_coords = operation[1].split(',')
            x_offset, y_offset = (int(parsed_coords[0]), int(parsed_coords[1]))
            x, y = coords[right]
            coords[name] = (x + x_offset, y + y_offset)

print(coords["SHOVEL"])

