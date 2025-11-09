'''# N-Queens Problem with first Queen already placed

def is_safe(board, row, col, n):
    # Check row on left
    for i in range(col):
        if board[row][i] == 1:
            return False

    # Upper diagonal
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Lower diagonal
    i, j = row, col
    while i < n and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True


def solve(board, col, n):
    # If all queens are placed
    if col == n:
        return True

    # Try all rows for this column
    for row in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1

            if solve(board, col + 1, n):
                return True

            board[row][col] = 0  # backtrack
    return False


# -------- MAIN PROGRAM --------
n = 4

# Create empty board
board = [[0 for _ in range(n)] for _ in range(n)]

# Place first queen (example: first row, first column)
board[0][0] = 1

# Solve for remaining queens starting from column 1
solve(board, 1, n)

# Print final matrix
print("Final N-Queens Matrix:")
for row in board:
    print(row) '''      
    
# N-Queens Problem with first Queen already placed

def is_safe(board, row, col, n):
    # Check row on left
    for i in range(col):
        if board[row][i] == 1:
            return False

    # Upper diagonal
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Lower diagonal
    i, j = row, col
    while i < n and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True
def solve(board, col, n):
    # If all queens are placed
    if col == n:
        return True

    # Try all rows for this column
    for row in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1

            if solve(board, col + 1, n):
                return True

            board[row][col] = 0  # backtrack

    return False


# -------- MAIN PROGRAM --------
n = 4   # change n to 8 for 8-Queens

# Create empty board
board = [[0 for _ in range(n)] for _ in range(n)]

# Place first queen (example: first row, first column)
board[0][0] = 1

# Solve for remaining queens starting from column 1
solve(board, 1, n)

# Print final matrix
print("Final N-Queens Matrix:")
for row in board:
    print(row)
