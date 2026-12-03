from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode)
parser.parse()

parser.build_boards()
board = parser.get_board()

print(board)

squares = 0

coords = set()
for i in range(board.height):
    for j in range(board.width):
        if board.items[i][j] == '#':
            coords.add((i, j))

for (i, j) in coords:
    for (k, m) in coords:
        i_length = k - i
        j_length = m - j

        if i > k:
            continue

        if j >= m:
            continue

        i_new = k + j_length
        j_new = m - i_length
        k_new_1 = i_new - i_length
        m_new_1 = j_new - j_length


        if (i_new, j_new) in coords and (k_new_1, m_new_1) in coords:
            squares += 1

print(squares)

