def print_board(board):
    """Display the board with Q for queens and . for empty spaces"""
    n = len(board)
    for row in board:
        print(" ".join("Q" if cell == 1 else "." for cell in row))
    print()


def is_safe(board, row, col):
    """Check if placing a queen at (row, col) is safe"""
    n = len(board)
    
    # Check row on left side
    for j in range(col):
        if board[row][j] == 1:
            return False
    
    # Check upper-left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1
    
    # Check lower-left diagonal
    i, j = row + 1, col - 1
    while i < n and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1
    
    return True


def solve_nqueens(board, col):
    """Solve n-queens using backtracking"""
    n = len(board)
    
    # Base case: all queens placed
    if col >= n:
        return True
    
    # Try placing queen in each row of current column
    for row in range(n):
        # Skip if queen already placed (for pre-placed queen)
        if board[row][col] == 1:
            if solve_nqueens(board, col + 1):
                return True
        # Try placing queen if position is safe
        elif is_safe(board, row, col):
            board[row][col] = 1
            
            if solve_nqueens(board, col + 1):
                return True
            
            board[row][col] = 0  # Backtrack
    
    return False


# Driver Code
n = int(input("Enter the size of the board (n): "))

# Optional: Place first queen
place_first = input("Do you want to place the first queen? (y/n): ").lower()

board = [[0 for _ in range(n)] for _ in range(n)]

if place_first == 'y':
    first_row = int(input(f"Enter row index for first queen (0 to {n-1}): "))
    first_col = int(input(f"Enter column index for first queen (0 to {n-1}): "))
    board[first_row][first_col] = 1
    print(f"\nFirst queen placed at ({first_row}, {first_col})")

print("\nSolving...")

if solve_nqueens(board, 0):
    print("\nSolution found!")
    print_board(board)
else:
    print("\nNo solution exists with the given configuration.")