from collections import defaultdict, deque, Counter
from itertools import combinations
from math import sqrt

from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode)
parser.parse()

lines = parser.get_input_lines()

connections = defaultdict(set)
unique_numbers = set()

for line in lines:
    print(line)
    left, right = line.split('-')
    left = int(left)
    numbers = [int(number) for number in right.split(',')]
    for number in numbers:
        connections[number].add(left)
        connections[left].add(number)
        unique_numbers.add(left)
        unique_numbers.add(number)

print(unique_numbers)

print(len(unique_numbers))

corners = []

for item in unique_numbers:
    if len(connections[item]) == 2:
        corners.append(item)

pairs = list(combinations(corners, 2))

half_distance = sqrt(len(unique_numbers)) - 1

print(int(half_distance))

numbers_with_half_distance = defaultdict(int)

distances = defaultdict(int)

for i, pair in enumerate(pairs):
    if i % 100_000 == 0:
        print(f"{i} of {len(pairs)}")
    if pair in distances:
        continue

    left, right = pair
    seen = {left}
    queue = deque([(left, 0)])

    while queue:
        node, node_distance = queue.popleft()
        if node_distance == half_distance:
            numbers_with_half_distance[node] += 1
        if node == right:
            distances[(left, right)] = node_distance
            break
        for next_node in connections[node]:
            if next_node not in seen:
                seen.add(next_node)
                queue.append((next_node, node_distance + 1))

print(distances)
print(len(distances))
print(numbers_with_half_distance)
print(Counter(numbers_with_half_distance).most_common(1))
