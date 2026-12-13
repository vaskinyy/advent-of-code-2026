from z3 import Int, Solver, sat, If

from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode, strip=False)
parser.parse()

lines = parser.get_input_lines()

# start = cur = Int(f"acc_0")
# s = Solver()
#
# for i, line in enumerate(lines, 1):
#     left, _, right = line.partition(" if ")
#     cond = left.split("=")[1]
#
#     value = eval(cond, {}, {"acc": cur})
#     if right:
#         value = If(eval(right, {}, {"acc": cur}), value, cur)
#
#     next = Int(f"acc_{i}")
#     s.add(next == value)
#     cur = next
#
# s.add(cur == 2026)
# s.add(start >= -78011799954348, start <= 76687302436901)
#
# values = []
# while s.check() == sat:
#     solution = s.model()[start].as_long()
#     values.append(solution)
#     s.add(start != solution)
#     print(len(values), values)
#
# print(values)
#

def merge_intervals(intervals):
    merged = []
    for left, right in sorted(intervals):
        if merged and left <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], right))
        else:
            merged.append((left, right))
    return merged

intervals = [(2026, 2026)]

for line in reversed(lines):
    left, _, right = line.partition(" if ")
    left_cond = left.split("=")[1]

    left_cond_parts = left_cond.strip().split(' ')
    item1 = left_cond_parts[0]
    sign = left_cond_parts[1]
    item2 = left_cond_parts[2]

    # print(item1, sign, item2)

    split_point = None

    if right:
        right_cond_parts = right.split(' ')
        item1_right = right_cond_parts[0]
        sign_right = right_cond_parts[1]
        item2_right = right_cond_parts[2]
        split_point = int(item2_right)


    new_intervals = []
    for int_left, int_right in intervals:
        if item1 == "acc":
            new_left = int_left + int(item2) if sign == "-" else int_left - int(item2)
            new_right = int_right + int(item2) if sign == "-" else int_right - int(item2)
        else:
            new_left = int(item1) - int_right
            new_right = int(item1) - int_left

        if split_point is not None:
            if sign_right == ">":
                new_left = max(new_left, split_point + 1)
                int_right = min(int_right, split_point)
            else:
                new_right = min(new_right, split_point - 1)
                int_left = max(int_left, split_point)
            if int_left <= int_right:
                new_intervals.append((int_left, int_right))

        if new_left <= new_right:
            new_intervals.append((new_left, new_right))
    intervals = new_intervals
    intervals = merge_intervals(intervals)
print(sum(int_right - int_left + 1 for int_left, int_right in intervals))



