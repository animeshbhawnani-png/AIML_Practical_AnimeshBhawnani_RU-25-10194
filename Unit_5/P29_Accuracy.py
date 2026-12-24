# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Calculate the accuracy of a classifier using a confusion matrix (TP, TN, FP, FN)
# Description: Experiment 29: Write a Python program to calculate the accuracy of a classifier using a confusion matrix (True Positive, True Negative, False Positive, False Negative) and display the accuracy percentage.

# Rows: actual positive, negative. Columns: predicted positive, negative.
matrix = [[40, 5], [10, 45]]
tp, fn = matrix[0]
fp, tn = matrix[1]
accuracy = (tp + tn) / (tp + tn + fp + fn)
print(f"Accuracy: {accuracy:.2%}")
