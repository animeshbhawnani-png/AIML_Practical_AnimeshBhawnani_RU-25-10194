% Name: Animesh Bhawnani
% ERP: RU-25-10194
% Question: Develop a timetable database and answer queries regarding faculty, subjects, and classrooms
% Description: Experiment 4: Develop a Visual Prolog program to represent a College Timetable Knowledge Base and answer queries about faculty, subjects, and classrooms.

DOMAINS
    day = symbol
    faculty = symbol
    subject = symbol
    room = symbol
PREDICATES
    nondeterm lecture(day, integer, faculty, subject, room)
CLAUSES
    lecture(monday, 9, sharma, aiml, r101).
    lecture(monday, 10, mehta, maths, r102).
    lecture(tuesday, 9, roy, python, lab1).
GOAL
    lecture(monday, 9, F, S, R), write(F, " ", S, " ", R), nl.

% lecture(D, T, roy, S, R), write(D, " ", T, " ", S, " ", R).
% lecture(D, T, F, maths, R), write(F, " ", R).
% lecture(D, T, F, S, r101), write(F, " ", S).
