# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Develop a simple Naive Bayes classifier for a small dataset
# Description: Experiment 25: Write a Python program (using scikit-learn or NumPy) to compute probabilities using the Naive Bayes Classification approach for a small dataset.

import numpy as np

# Email features: contains "free", contains a link
data = np.array([[1, 1], [1, 1], [1, 0], [0, 1],
                 [0, 0], [0, 1], [1, 0], [0, 0]])
labels = np.array(["Spam"] * 4 + ["Normal"] * 4)
email = [1, 1]
scores = {}

for label in ["Spam", "Normal"]:
    group = data[labels == label]
    prior = len(group) / len(data)
    likelihood = np.mean(group == email, axis=0)
    scores[label] = prior * likelihood[0] * likelihood[1]

for label in scores:
    print(label, "probability:", scores[label] / sum(scores.values()))
print("Prediction:", max(scores, key=scores.get))
