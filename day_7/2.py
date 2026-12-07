from parsers.input_parser import InputParser
from z3 import Reals, Solver, sat

test_mode = False

parser = InputParser(test_mode)
parser.parse()

lines = parser.get_input_lines()

operands = []
coords = dict()

for line in lines:
    elements = line.split(' ')
    left = elements[0]
    if elements[2] == "at":
        operation = ("at", elements[3])
    elif elements[2] == "between":
        operation = ("between", elements[3], elements[5])
    else:
        operation = ("from", elements[2], elements[4])
    operands.append((left, operation))

    for name in elements:
        if name.isupper() and name not in coords:
            coords[name] = Reals(f"{name}_x {name}_y")

solver = Solver()

for name, operation in operands:
    if operation[0] == "at":
        parsed_coords = operation[1].split(',')
        x, y = coords[name]
        solver.add(x == int(parsed_coords[0]), y == int(parsed_coords[1]))
    elif operation[0] == "between":
        left = operation[1]
        right = operation[2]
        x1, y1 = coords[left]
        x2, y2 = coords[right]
        x, y = coords[name]
        solver.add(2 * x == x1 + x2, 2 * y == y1 + y2)
    elif operation[0] == "from":
        right = operation[2]
        parsed_coords = operation[1].split(',')
        x_offset, y_offset = (int(parsed_coords[0]), int(parsed_coords[1]))
        x, y = coords[right]
        x1, y1 = coords[name]
        solver.add(x1 == x + x_offset, y1 == y + y_offset)

if solver.check() != sat:
    raise ValueError("No solution")

model = solver.model()
x, y = coords["X"]
coords["X"] = (model.eval(x).as_long(), model.eval(y).as_long())
print(*coords["X"], sep=",")
