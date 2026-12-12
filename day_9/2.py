from models.board import get_coords_around_cross, create_str_board
from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode)
parser.parse()

parser.build_boards()

board = parser.get_board()

print(board)

OBS = "obstacle"
AMB = "ambiguous"
CON = "connection"

### F L J 7 - | # .

# Reuse the same deductions after a guess; only revisit affected tiles.
def deduce(board, pending=None):
    if pending is None:
        pending = [(i, j) for i in range(board.height) for j in range(board.width)]
    while pending:
        i, j = pending.pop()
        changed = False
        coords = get_coords_around_cross(i, j, board.height, board.width)
        if board.items[i][j] == '.':

            left = AMB
            if (i, j - 1) not in coords or board.items[i][j - 1] in ["#", "J", "7", "|"]:
                left = OBS
            elif board.items[i][j - 1] in ["F", "L", "-"]:
                left = CON
            elif board.items[i][j - 1] == '.':
                left = AMB
            else:
                print("Invariant")

            right = AMB
            if (i, j + 1) not in coords or board.items[i][j + 1] in ["#", "F", "L", "|"]:
                right = OBS
            elif board.items[i][j + 1] in ["J", "7", "-"]:
                right = CON
            elif board.items[i][j + 1] == '.':
                right = AMB
            else:
                print("Invariant")

            top = AMB
            if (i - 1, j) not in coords or board.items[i - 1][j] in ["#", "-", "L", "J"]:
                top = OBS
            elif board.items[i - 1][j] in ["7", "F", "|"]:
                top = CON
            elif board.items[i - 1][j] == '.':
                top = AMB
            else:
                print("Invariant")

            bottom = AMB
            if (i + 1, j) not in coords or board.items[i + 1][j] in ["#", "-", "F", "7"]:
                bottom = OBS
            elif board.items[i + 1][j] in ["J", "L", "|"]:
                bottom = CON
            elif board.items[i + 1][j] == '.':
                bottom = AMB
            else:
                print("Invariant")


            sides = [left, top, right, bottom]
            if sides.count(CON) > 2 or sides.count(OBS) > 2:
                return False

            if sides.count(CON) in [2, 1, 0] and sides.count(OBS) == 2:
                if left in [CON, AMB] and right in [CON, AMB]:
                    board.items[i][j] = '-'
                    changed = True
                elif top in [CON, AMB] and bottom in [CON, AMB]:
                    board.items[i][j] = '|'
                    changed = True
                elif bottom in [CON, AMB] and right in [CON, AMB]:
                    board.items[i][j] = 'F'
                    changed = True
                elif top in [CON, AMB] and left in [CON, AMB]:
                    board.items[i][j] = 'J'
                    changed = True
                elif left in [CON, AMB] and bottom in [CON, AMB]:
                    board.items[i][j] = '7'
                    changed = True
                elif top in [CON, AMB] and right in [CON, AMB]:
                    board.items[i][j] = 'L'
                    changed = True

            if sides.count(CON) == 2 and sides.count(OBS) in [1, 0]:
                if left in [CON] and right in [CON]:
                    board.items[i][j] = '-'
                    changed = True
                elif top in [CON] and bottom in [CON]:
                    board.items[i][j] = '|'
                    changed = True
                elif bottom in [CON] and right in [CON]:
                    board.items[i][j] = 'F'
                    changed = True
                elif top in [CON] and left in [CON]:
                    board.items[i][j] = 'J'
                    changed = True
                elif left in [CON] and bottom in [CON]:
                    board.items[i][j] = '7'
                    changed = True
                elif top in [CON] and right in [CON]:
                    board.items[i][j] = 'L'
                    changed = True
        if changed:
            pending.extend(coords)
    return True

deduce(board)

print(board)

print_times = {
'|': 2,
'-': 3,
'F': 5,
'7': 7,
'L': 11,
'J': 13,
}

left_horizontals = ["-", "L", "F"]
right_horizontals = ["-", "7", "J"]

top_verticals = ["|", "7", "F"]
bottom_verticals = ["|", "J", "L"]




target_board = board

trace_count = sum(item != '#' for row in board.items for item in row)
def connected(board):
    links = {
        '|': [(-1, 0), (1, 0)], '-': [(0, -1), (0, 1)],
        'F': [(1, 0), (0, 1)], '7': [(1, 0), (0, -1)],
        'L': [(-1, 0), (0, 1)], 'J': [(-1, 0), (0, -1)],
        '.': [(-1, 0), (1, 0), (0, -1), (0, 1)], '#': [],
    }
    reached = set()
    pending = [(0, 0)]
    while pending:
        i, j = pending.pop()
        if (i, j) in reached:
            continue
        reached.add((i, j))
        for di, dj in links[board.items[i][j]]:
            ni, nj = i + di, j + dj
            if (
                0 <= ni < board.height and 0 <= nj < board.width
                and (-di, -dj) in links[board.items[ni][nj]]
                and (ni, nj) not in reached
            ):
                pending.append((ni, nj))
    return len(reached) == trace_count

stack = [((0, 0), (0, 1), board, {(0, 0)})]

while stack:
    prev, cur, cur_board, visited = stack.pop()

    board = cur_board

    if cur == (0, 0):
        if len(visited) == trace_count:
            target_board = board
            break
        continue

    if cur in visited:
        continue
    visited = visited | {cur}

    coords = get_coords_around_cross(cur[0], cur[1], board.height, board.width)
    coords.remove(prev)

    item = board.items[cur[0]][cur[1]]

    coords_to_go = []
    for (i, j) in coords:
        # left
        if (cur[0], cur[1] - 1) == (i, j):
            left_item = board.items[i][j]
            if left_item in left_horizontals and item in right_horizontals:
                coords_to_go.append((i, j, left_item))
            if left_item == '.' and item in right_horizontals:
                for item_to_add in left_horizontals:
                    coords_to_go.append((i, j, item_to_add))

        # right
        if (cur[0], cur[1] + 1) == (i, j):
            right_item = board.items[i][j]
            if right_item in right_horizontals and item in left_horizontals:
                coords_to_go.append((i, j, right_item))
            if right_item == '.' and item in left_horizontals:
                for item_to_add in right_horizontals:
                    coords_to_go.append((i, j, item_to_add))

        # top
        if (cur[0] - 1, cur[1]) == (i, j):
            top_item = board.items[i][j]
            if top_item in top_verticals and item in bottom_verticals:
                coords_to_go.append((i, j, top_item))
            if top_item == '.' and item in bottom_verticals:
                for item_to_add in top_verticals:
                    coords_to_go.append((i, j, item_to_add))

        # bottom
        if (cur[0] + 1, cur[1]) == (i, j):
            bottom_item = board.items[i][j]
            if bottom_item in bottom_verticals and item in top_verticals:
                coords_to_go.append((i, j, bottom_item))
            if bottom_item == '.' and item in top_verticals:
                for item_to_add in bottom_verticals:
                    coords_to_go.append((i, j, item_to_add))

    for (i, j, item_to_add) in coords_to_go:
        for di, dj, outgoing, incoming in [
            (0, -1, right_horizontals, left_horizontals),
            (0, 1, left_horizontals, right_horizontals),
            (-1, 0, bottom_verticals, top_verticals),
            (1, 0, top_verticals, bottom_verticals),
        ]:
            ni, nj = i + di, j + dj
            neighbor = (
                board.items[ni][nj]
                if 0 <= ni < board.height and 0 <= nj < board.width
                else '#'
            )
            if neighbor != '.' and (
                (item_to_add in outgoing) != (neighbor in incoming)
            ):
                break
        else:
            new_board = board
            if board.items[i][j] != item_to_add:
                new_board = create_str_board(board.items)
                new_board.items[i][j] = item_to_add
                if not deduce(new_board, get_coords_around_cross(i, j, board.height, board.width)):
                    continue
                if not connected(new_board):
                    continue
            stack.append((cur, (i, j), new_board, visited))


print(target_board)





total = 0
total_ambs = 0
for i in range(board.height):
    for j in range(board.width):
        item = board.items[i][j]
        if item == '.':
            total_ambs += 1

        if item not in print_times:
            continue

        total += (1 + i + j*1000) * print_times[item]

print(total)
print(total_ambs)

