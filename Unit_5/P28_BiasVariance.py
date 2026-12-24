# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Demonstrate the Bias-Variance tradeoff by testing a classifier with varying thresholds/constraints
# Description: Experiment 28: Write a Python program to demonstrate the Bias-Variance tradeoff by testing a classifier with varying complexity/thresholds.

# Class 1 occupies the middle range. Training labels at 5 and 9 are noisy.
train_x = list(range(15))
train_y = [0, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0]
test_x = [0.2, 1.2, 2.2, 3.2, 4.2, 5.2, 6.2, 7.2, 8.2, 9.2, 10.2, 11.2, 12.2, 13.2]
test_y = [0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0]


def predict(x, k):
    distances = []
    for i in range(len(train_x)):
        distances.append((abs(x - train_x[i]), i))
    distances.sort()
    votes = 0
    for distance, i in distances[:k]:
        votes += train_y[i]
    return int(votes > k / 2)


def accuracy(values, labels, k):
    correct = 0
    for x, label in zip(values, labels):
        if predict(x, k) == label:
            correct += 1
    return correct / len(values)


print("Neighbours  Train  Test")
for k in [15, 3, 1]:
    train = accuracy(train_x, train_y, k)
    test = accuracy(test_x, test_y, k)
    print(f"{k:10}  {train:5.0%}  {test:4.0%}")
