from collections import defaultdict, deque, Counter
from itertools import combinations
from math import sqrt

from parsers.input_parser import InputParser
from models.board import create_int_board, get_rotated_90, get_transposed_board, get_mirrored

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


print(len(unique_numbers))

corners = []


half_distance = int(sqrt(len(unique_numbers)) - 1)

print(int(half_distance))

distances = defaultdict(int)


def steps_from(start_node):
    steps = {start_node: 0}
    queue = deque([start_node])

    while queue:
        node = queue.popleft()
        for next_node in connections[node]:
            if next_node not in steps:
                steps[next_node] = steps[node] + 1
                queue.append(next_node)
    return steps


corners = []

for item in unique_numbers:
    if len(connections[item]) == 2:
        corners.append(item)

print(corners)


corner_a = corners[0]
from_a = steps_from(corner_a)

corner_b = corner_a
for corner in corners:
    if corner_a == corner:
        continue
    if from_a[corner] == half_distance:
        corner_b = corner
        break

from_b = steps_from(corner_b)

board = []
for i in range(half_distance+1):
    board_line = []
    for j in range(half_distance+1):
        board_line.append(0)
    board.append(board_line)

coords = {}
for node in connections:
    y = (from_a[node] + from_b[node] - half_distance) // 2
    x = from_a[node] - y
    coords[node] = (x, y)
    board[x][y] = node

print(board)

int_board = create_int_board(board)


for _ in range(2):
    for _ in range(4):
        for i in range(int_board.height):
            for j in range(int_board.width):
                if int_board.items[i][j] == 1:
                    offset_i = 47 - i
                    offset_j = 30 - j

        for i in range(int_board.height):
            for j in range(int_board.width):
                if int_board.items[i][j] == 1:
                    print(int_board.items[i][j], i + offset_i, j + offset_j)
                if int_board.items[i][j] == 2:
                    print(int_board.items[i][j], i + offset_i, j + offset_j)
                if int_board.items[i][j] == 3:
                    print(int_board.items[i][j], i + offset_i, j + offset_j)
                if int_board.items[i][j] == 2026:
                    print(int_board.items[i][j], i + offset_i, j + offset_j)
        int_board = get_rotated_90(int_board)
        print("---")
    int_board = get_mirrored(int_board)