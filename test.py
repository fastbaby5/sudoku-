import random

def is_valid(board, row, col, num):
    for i in range(9):
        if board[row][i] == num: return False
        if board[i][col] == num: return False
        if board[3*(row//3) + i//3][3*(col//3) + i%3] == num: return False
    return True

def solve(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                nums = list(range(1, 10))
                random.shuffle(nums)
                for num in nums:
                    if is_valid(board, row, col, num):
                        board[row][col] = num
                        if solve(board):
                            return True
                        board[row][col] = 0
                return False
    return True

# Generate a complete board
board = [[0]*9 for _ in range(9)]
solve(board)

for row in board:
    print(row)
