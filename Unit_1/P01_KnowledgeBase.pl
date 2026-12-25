% Name: Animesh Bhawnani
% ERP: RU-25-10194
% Question: Create a simple Knowledge Base using facts, predicates, clauses, and goals (Student-Course Database)
% Description: Experiment 1: Write a basic Visual Prolog program to define a simple Knowledge Base of facts (e.g., student-course enrollment or a "likes" relationship database) to understand the core structure of Domains, Predicates, Clauses, and Goals.

% Domains: Student, Course

% Predicates: enrolled/2, studies_ai/1

% Clauses (Facts)
enrolled(animesh, aiml).
enrolled(akshay, python).
enrolled(riya, maths).
enrolled(amit, aiml).
enrolled(rahul, java).
enrolled(aditya, aiml).

% Clauses (Rule)
studies_ai(S) :- enrolled(S, aiml).

% Goals
% ?- studies_ai(S).
% ?- enrolled(akshay, Course).
% ?- enrolled(Student, java).