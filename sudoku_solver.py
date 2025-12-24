import sys

def solve_board(position):
    global board
    next_position = list(position)
    position_found = False
    while not position_found:
        if board[next_position[0]][next_position[1]] == 0:
            position_found = True
            break
        next_position[0] += (next_position[1] + 1) // 9
        next_position[1] = (next_position[1] + 1) % 9
        if next_position[0] >= 9:
            return True

    for number in range(1, 9 + 1):
        if is_number_legal(number, tuple(next_position)):
            board[next_position[0]][next_position[1]] = number
            next_step = solve_board(tuple(next_position))
            if next_step:
                return True

    board[next_position[0]][next_position[1]] = 0
    return False


def is_number_legal(number, position):
    global board
    row = position[0]
    column = position[1]

    for i in range(9):
        if board[row][i] == number:
            return False

    for i in range(9):
        if board[i][column] == number:
            return False

    square_row = position[0] // 3
    square_column = position[1] // 3

    for i in range(square_row * 3, square_row * 3 + 3):
        for j in range(square_column * 3, square_column * 3 + 3):
            if board[i][j] == number:
                return False

    return True


input_file = open(sys.argv[1])

board = []

for line in input_file:
    board.append([int(x) for x in list(line.strip())])

input_file.close()

status = solve_board((0, 0))

if status:
    for i in range(9):
        if i % 3 == 0 and i > 0:
            print("---+---+---")
        for j in range(9):
            if j % 3 == 0 and j > 0:
                print("|", end = "")
            print(board[i][j], end = "")
        print("")
else:
    print("Unsolveable")
