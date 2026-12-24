# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Predict examination outcomes using attendance and internal assessment data
# Description: Experiment 27: Write a Python program for Student Exam Performance Prediction using attendance and internal assessment scores (rule-based or simple classifier).

# Name, attendance percentage, internal marks out of 40
students = [("Animesh", 90, 32), ("Riya", 68, 30), ("Amit", 80, 12)]

for name, attendance, marks in students:
    if attendance >= 75 and marks >= 16:
        print(name, "Predicted pass")
    else:
        print(name, "Predicted fail")
