# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Apply Min-Max Scaling and Standardization techniques to numerical data
# Description: Experiment 26: Write a Python program (using pandas/scikit-learn) to normalize numerical data using Min-Max Scaling and Standardization.

import pandas as pd

marks = pd.Series([40, 50, 60, 70, 80])
scaled = (marks - marks.min()) / (marks.max() - marks.min())
standard = (marks - marks.mean()) / marks.std(ddof=0)
print(pd.DataFrame({"Marks": marks, "Min-Max": scaled, "Z-score": standard}).round(3))
