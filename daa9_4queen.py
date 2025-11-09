# 4-Queens Problem with first Queen already placed

def is_safe(board, row, col):
    # Check left side of same row
    for j in range(col):
        if board[row][j] == 1:
            return False

    # Check upper diagonal
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check lower diagonal
    i, j = row, col
    while i < 4 and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True


def solve(board, col):
    # If all queens placed
    if col == 4:
        return True

    # Try all rows in this column
    for row in range(4):
        if is_safe(board, row, col):
            board[row][col] = 1

            if solve(board, col + 1):
                return True

            board[row][col] = 0   # backtracking
    return False


# -------- MAIN PROGRAM --------
board = [[0 for _ in range(4)] for _ in range(4)]

# First queen already placed at (0,0)
board[0][0] = 1

# Solve remaining queens starting from column 1
solve(board, 1)

# Print final 4-Queens matrix
print("Final 4-Queens Matrix:")
for row in board:
    print(row)
