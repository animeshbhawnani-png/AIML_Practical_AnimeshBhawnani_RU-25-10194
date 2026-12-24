# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Recommend elective courses based on student interests and skills
# Description: Experiment 14: Write a Python program for a University Course Advisory system that recommends elective courses based on student interests.

interests = ["AI", "Web"]
skills = ["Python", "HTML"]
courses = [
    ("Machine Learning", "AI", "Python"),
    ("Web Design", "Web", "HTML"),
    ("Robotics", "AI", "C++")
]

for course, interest, skill in courses:
    if interest in interests and skill in skills:
        print("Recommended:", course)
