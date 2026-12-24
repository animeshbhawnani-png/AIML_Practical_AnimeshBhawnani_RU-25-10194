# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Implement a rule-based/distance-based classifier for loan approval and evaluate it with precision, recall, and F1-score
# Description: Experiment 30: Write a Python program to implement a simple distance-based or rule-based classification algorithm for a Loan Approval system and evaluate it using precision, recall, and F1-score.

# Fictional data: monthly income, credit score, actual approval
loans = [(45000, 750, True), (38000, 720, False), (32000, 710, False),
         (28000, 740, True), (25000, 640, False), (42000, 680, False)]
tp = fp = fn = 0

for income, score, actual in loans:
    approved = income >= 30000 and score >= 700
    print(income, score, "Predicted approval:", approved)
    if approved and actual:
        tp += 1
    elif approved:
        fp += 1
    elif actual:
        fn += 1

precision = tp / (tp + fp)
recall = tp / (tp + fn)
f1 = 2 * precision * recall / (precision + recall)
print("Precision:", round(precision, 3))
print("Recall:", round(recall, 3))
print("F1-score:", round(f1, 3))
