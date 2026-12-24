# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Handle uncertain reasoning using confidence values and probability weights
# Description: Experiment 21: Write a Python program to handle uncertain reasoning by assigning and calculating confidence factors/probability weights to rule-based outcomes.

# Independent supporting rules for a weak battery
evidence = {"dim lights": 0.9, "slow starter": 0.8}
weights = {"dim lights": 0.7, "slow starter": 0.6}

confidence = 0
for symptom in evidence:
    support = evidence[symptom] * weights[symptom]
    print(symptom, "support:", support)
    confidence += (1 - confidence) * support

print("Weak battery confidence:", round(confidence, 4))
