% Name: Animesh Bhawnani
% ERP: RU-25-10194
% Question: Create a simple Knowledge Base using facts, predicates, clauses, and goals (Student-Course Database)
% Description: Experiment 1: Write a basic Visual Prolog program to define a simple Knowledge Base of facts (e.g., student-course enrollment or a "likes" relationship database) to understand the core structure of Domains, Predicates, Clauses, and Goals.

DOMAINS
    student = symbol
    course = symbol
PREDICATES
    nondeterm enrolled(student, course)
    nondeterm studies_ai(student)
CLAUSES
    enrolled(animesh, aiml).
    enrolled(riya, maths).
    enrolled(amit, aiml).
    studies_ai(S) :- enrolled(S, aiml).
GOAL
    studies_ai(S), write(S), nl.

% enrolled(riya, Course), write(Course).
