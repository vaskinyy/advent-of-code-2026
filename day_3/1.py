from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode)
parser.parse()

parser.build_boards()
board = parser.get_board()

print(board)

squares = 0

for i in range(board.height):
    for j in range(board.width):
        if board.items[i][j] == '#':
            for l in range(i, board.height):
                    length = l - i

                    if length <= 0:
                        continue

                    i_length = i + length
                    j_length = j + length

                    if j_length >= board.width:
                        continue

                    if board.items[i][j_length] == '#' and board.items[i_length][j] == '#' and board.items[i_length][j_length] == '#':
                        squares += 1

print(squares)

