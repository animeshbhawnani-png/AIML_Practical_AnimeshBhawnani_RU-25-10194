# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Create a Legal Eligibility Checker using rule-based reasoning
# Description: Experiment 17: Write a Python program for a Legal Eligibility Checker that determines voting, driving, or employment eligibility using rule-based reasoning.

# Fictional classroom rules
age = 19
citizen = True
registered = True
has_license = False

print("Voting eligible:", age >= 18 and citizen and registered)
print("Driving eligible:", age >= 18 and has_license)
print("Employment eligible:", age >= 18)
