# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Represent the classic AI Blocks World Problem and check the validity of stacking states
# Description: Experiment 13: Write a Python program to represent the classic AI Blocks World Problem and check the validity of stacking states (on, clear, on_table).

blocks = {"A", "B", "C"}


def valid(on, clear, on_table):
    if set(on) | on_table != blocks or set(on) & on_table:
        return False
    supports = set(on.values())
    if len(supports) != len(on) or clear != blocks - supports:
        return False
    for block in blocks:
        seen = set()
        while block in on:
            if block in seen:
                return False
            seen.add(block)
            block = on[block]
        if block not in on_table:
            return False
    return True


print("Single tower:", valid({"A": "B", "B": "C"}, {"A"}, {"C"}))
print("Shared support:", valid({"A": "C", "B": "C"}, {"A", "B"}, {"C"}))
print("Cycle:", valid({"A": "B", "B": "A"}, {"C"}, {"C"}))
