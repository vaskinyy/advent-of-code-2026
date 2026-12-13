from z3 import Int, Solver, sat, If

from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode, strip=False)
parser.parse()

lines = parser.get_input_lines()

start = cur = Int(f"acc_0")
s = Solver()

for i, line in enumerate(lines, 1):
    left, _, right = line.partition(" if ")
    cond = left.split("=")[1]

    value = eval(cond, {}, {"acc": cur})
    if right:
        value = If(eval(right, {}, {"acc": cur}), value, cur)

    next = Int(f"acc_{i}")
    s.add(next == value)
    cur = next

s.add(cur == 2026)
s.add(start >= -78011799954348, start <= 76687302436901)

values = []
while s.check() == sat:
    solution = s.model()[start].as_long()
    values.append(solution)
    s.add(start != solution)
    print(len(values), values)

print(values)

