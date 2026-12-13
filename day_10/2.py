from collections import deque

from models.board import get_coords_around_cross, create_str_board
from heapq import heappop, heappush
from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode, strip=False)
parser.parse()

lines = parser.get_input_lines()

current_lines = []

boards = []

for line in lines:
    if not line:
        boards.append(create_str_board(current_lines))
        current_lines = []
        continue
    current_lines.append(line)

boards.append(create_str_board(current_lines))

offsets = {
    "L": (0, -1),
    "R": (0, +1),
    "U": (-1, 0),
    "D": (+1, 0),
}


def solve_for_board(board):
    print(board)

    robots = []
    shelters = set()

    for i in range(board.height):
        for j in range(board.width):
            if board.items[i][j] == "@":
                robots.append((i, j))
                # board.items[i][j] = "."
            if board.items[i][j] == "S":
                shelters.add((i, j))

    distances = {coord: 0 for coord in shelters}
    queue = deque(shelters)
    while queue:
        i, j = queue.popleft()
        for coord in get_coords_around_cross(i, j, board.height, board.width):
            if board.items[coord[0]][coord[1]] != '#' and coord not in distances:
                distances[coord] = distances[(i, j)] + 1
                queue.append(coord)

    queue = [(max(distances[coord] for coord in robots), "", robots)]
    target_instructions = ""
    visited = {frozenset(robots): 0}
    while queue:
        _, cur_instructions, cur_robots = heappop(queue)

        if len(cur_instructions) > visited[frozenset(cur_robots)]:
            continue

        if len(set(cur_robots) & shelters) == len(shelters) and len(set(cur_robots)) == len(cur_robots):
            target_instructions = cur_instructions
            break

        for item in "RDUL":
            new_robots = []
            for (ri, rj) in cur_robots:
                coords = get_coords_around_cross(ri, rj, board.height, board.width)
                offset_i, offset_j = offsets[item]
                i, j = ri + offset_i, rj + offset_j
                if (i, j) in coords and board.items[i][j] in [".", "@", "S"]:
                    new_robots.append((i, j))
                else:
                    new_robots.append((ri, rj))
            new_distance = len(cur_instructions) + 1
            if new_distance >= visited.get(frozenset(new_robots), float('inf')):
                continue
            visited[frozenset(new_robots)] = new_distance
            remaining = max(distances[coord] for coord in new_robots)
            heappush(queue, (new_distance + remaining, cur_instructions + item, new_robots))



    return target_instructions

sums = []

for board in boards:
    distances = solve_for_board(board)
    print(distances)
    print(len(distances))
    sums.append(len(distances))

result = 1
for s in sums:
    result *= s
print(result)

