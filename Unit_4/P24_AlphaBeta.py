# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Implement Alpha-Beta Pruning to improve the efficiency of Min-Max search on a game tree
# Description: Experiment 24: Write a Python program to implement Alpha-Beta Pruning and demonstrate its improved efficiency over plain Min-Max search on a given game tree.

tree = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]


def minimax(node, maximize, alpha, beta, prune):
    global visited
    visited += 1
    if isinstance(node, int):
        return node

    best = -float("inf") if maximize else float("inf")
    for child in node:
        score = minimax(child, not maximize, alpha, beta, prune)
        if maximize:
            best = max(best, score)
            alpha = max(alpha, best)
        else:
            best = min(best, score)
            beta = min(beta, best)
        if prune and alpha >= beta:
            break
    return best


for prune in [False, True]:
    visited = 0
    value = minimax(tree, True, -float("inf"), float("inf"), prune)
    method = "Alpha-beta" if prune else "Minimax"
    print(method, "value:", value, "nodes visited:", visited)
