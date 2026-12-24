# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Calculate conditional and posterior probabilities using Bayes' Theorem for a diagnostic scenario
# Description: Experiment 19: Write a Python program to calculate conditional and posterior probabilities using Bayes' Theorem for a given diagnostic scenario.

# Factory inspection of 1000 parts
defective = 50
good = 950
true_positive = 45
false_positive = 19

prior = defective / (defective + good)
sensitivity = true_positive / defective
false_alarm = false_positive / good
positive = sensitivity * prior + false_alarm * (1 - prior)
posterior = sensitivity * prior / positive

print("P(positive | defective):", sensitivity)
print("P(positive | good):", false_alarm)
print("P(defective | positive):", round(posterior, 4))
