from models.board import get_coords_around_cross
from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode)
parser.parse()

parser.build_boards()

board = parser.get_board()

print(board)

changed = True

OBS = "obstacle"
AMB = "ambiguous"
CON = "connection"

### F L J 7 - | # .

while changed:
    changed = False
    for i in range(board.height):
        for j in range(board.width):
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

print(board)

print_times = {
'|': 2,
'-': 3,
'F': 5,
'7': 7,
'L': 11,
'J': 13,
}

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