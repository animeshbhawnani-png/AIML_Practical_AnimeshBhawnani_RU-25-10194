# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Implement a 3x3 Tic-Tac-Toe game-playing agent using Min-Max game-tree heuristics
# Description: Experiment 23: Write a Python program to implement a 3x3 Tic-Tac-Toe game-playing agent using the Min-Max algorithm (adversarial search).

board = list("XO..X.O..")
lines = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
         (0, 3, 6), (1, 4, 7), (2, 5, 8),
         (0, 4, 8), (2, 4, 6)]


def minimax(turn, depth):
    for a, b, c in lines:
        if board[a] == board[b] == board[c] != ".":
            if board[a] == "X":
                return 10 - depth, None
            return depth - 10, None
    if "." not in board:
        return 0, None

    best = -100 if turn == "X" else 100
    move = None
    other = "O" if turn == "X" else "X"
    for i in range(9):
        if board[i] == ".":
            board[i] = turn
            score, _ = minimax(other, depth + 1)
            board[i] = "."
            if (turn == "X" and score > best) or (turn == "O" and score < best):
                best, move = score, i
    return best, move


def show():
    for i in range(0, 9, 3):
        print(*board[i:i + 3])


show()
score, move = minimax("X", 0)
print("X plays cell", move + 1)
board[move] = "X"
show()
