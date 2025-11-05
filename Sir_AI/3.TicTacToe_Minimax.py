import math

# Function to print the Tic Tac Toe board
def print_board(board):
    for row in board:
        print("|".join(row))
    print("-" * 5)


# Check if there are moves remaining on the board
def is_moves_left(board):
    for row in board:
        if " " in row:
            return True
    return False


# Evaluation function to check winner
def evaluate(board):
    # Check rows for victory
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] and board[row][0] != " ":
            if board[row][0] == "X":
                return +10
            elif board[row][0] == "O":
                return -10

    # Check columns for victory
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != " ":
            if board[0][col] == "X":
                return +10
            elif board[0][col] == "O":
                return -10

    # Check diagonals for victory
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":
        if board[0][0] == "X":
            return +10
        elif board[0][0] == "O":
            return -10

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":
        if board[0][2] == "X":
            return +10
        elif board[0][2] == "O":
            return -10

    return 0


# Minimax function
def minimax(board, depth, is_max):
    score = evaluate(board)

    # If X has won
    if score == 10:
        return score - depth

    # If O has won
    if score == -10:
        return score + depth

    # If no moves left and no winner => draw
    if not is_moves_left(board):
        return 0

    # If it's the maximizer's move (X)
    if is_max:
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "X"
                    best = max(best, minimax(board, depth + 1, False))
                    board[i][j] = " "
        return best

    # If it's the minimizer's move (O)
    else:
        best = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "O"
                    best = min(best, minimax(board, depth + 1, True))
                    board[i][j] = " "
        return best

# Function to find the best move for AI (X)
def find_best_move(board):
    best_val = -math.inf
    best_move = (-1, -1)

    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "X"
                move_val = minimax(board, 0, False)
                board[i][j] = " "

                if move_val > best_val:
                    best_move = (i, j)
                    best_val = move_val

    return best_move
# Driver code
if __name__ == "__main__":
    board = [
        ["X", "O", "X"],
        ["O", "X", " "],
        [" ", " ", "O"]
    ]

    print("Current Board:")
    print_board(board)

    best_move = find_best_move(board)
    print(f"\nThe best move for X is: Row = {best_move[0]}, Column = {best_move[1]}")
