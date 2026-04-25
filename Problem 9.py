#9. Write a Python program to solve the N-Queens Problem using backtracking.

def is_safe(board, row, col, n):
    for i in range(row):
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True

def solve_nq(n):
    board = [-1]*n

    def solve(row):
        if row == n:
            print(board)
            return True
        for col in range(n):
            if is_safe(board, row, col, n):
                board[row] = col
                if solve(row+1):
                    return True
        return False

    solve(0)

solve_nq(4)