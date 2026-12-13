from models.board import get_coords_around_cross, create_str_board
from heapq import heappop, heappush
from parsers.input_parser import InputParser
from itertools import permutations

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


def dijkstra(board_coords, start, end):
    queue = [(0, start)]
    visited = set()

    while queue:
        distance, current_cell = heappop(queue)

        if current_cell in visited:
            continue
        visited.add(current_cell)

        if current_cell == end:
            return distance

        i, j = current_cell
        coords = get_coords_around_cross(i, j, board.height, board.width)
        for coord in coords:
            if board.items[coord[0]][coord[1]] != '#' and coord not in visited:
                heappush(queue, (distance + 1, coord))

    return None

def solve_for_board(board):
    print(board)

    robots = []
    shelters =[]

    for i in range(board.height):
        for j in range(board.width):
            if board.items[i][j] == "@":
                robots.append((i, j))
            if board.items[i][j] == "S":
                shelters.append((i, j))

    visited = set()
    distances = []
    for (ri, rj) in robots:
        shortest_path = ((0, 0), 999999999)
        for (shi, shj) in shelters:
            if (shi, shj) in visited:
                continue
            distance = dijkstra(board, (ri, rj), (shi, shj))
            if distance is not None and shortest_path[1] > distance:
                shortest_path = ((shi, shj), distance)
        visited.add(shortest_path[0])
        distances.append(shortest_path[1])
    return distances

sums = []

for board in boards:
    distances = solve_for_board(board)
    print(distances)
    print(sum(distances))
    sums.append(sum(distances))

result = 1
for s in sums:
    result *= s
print(result)
