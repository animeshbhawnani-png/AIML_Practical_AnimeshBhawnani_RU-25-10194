# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Build a rule-based Expert System for Fault Diagnosis using IF-THEN production rules
# Description: Experiment 18: Write a Python program to build a rule-based Expert System for Fault Diagnosis (e.g., car trouble) using IF-THEN production rules.

engine_starts = False
lights_dim = True
fuel_empty = False

if not engine_starts and lights_dim:
    print("Possible fault: weak battery")
elif not engine_starts and fuel_empty:
    print("Possible cause: empty fuel tank")
elif not engine_starts:
    print("Possible fault: starter or ignition")
else:
    print("No starting fault detected")
