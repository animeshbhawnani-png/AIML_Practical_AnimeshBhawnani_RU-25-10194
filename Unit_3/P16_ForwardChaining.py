# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Represent knowledge using a Semantic Network and infer new facts using Forward Chaining
# Description: Experiment 16: Write a Python program to represent knowledge using a Semantic Network (as a graph/dictionary) and infer new facts using Forward Chaining.

# Each node points to its parent categories.
network = {"Tweety": ["Bird"], "Bird": ["Animal"], "Animal": ["Living thing"]}
facts = {"Tweety"}
changed = True

while changed:
    changed = False
    for node, parents in network.items():
        if node in facts:
            for parent in parents:
                if parent not in facts:
                    facts.add(parent)
                    print("Tweety belongs to:", parent)
                    changed = True
