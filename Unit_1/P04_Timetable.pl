% Name: Animesh Bhawnani
% ERP: RU-25-10194
% Question: Develop a timetable database and answer queries regarding faculty, subjects, and classrooms
% Description: Experiment 4: Develop a Visual Prolog program to represent a College Timetable Knowledge Base and answer queries about faculty, subjects, and classrooms.

% Domains: Day, Time, Faculty, Subject, Classroom

% Predicates: lecture/5, teaches/2, classroom/2

% Clauses (Facts)

% Monday
lecture(monday, 9, sharma, aiml, r101).
lecture(monday, 10, mehta, maths, r102).
lecture(monday, 11, roy, python, lab1).

% Tuesday
lecture(tuesday, 9, verma, java, lab2).
lecture(tuesday, 10, gupta, dsa, r103).
lecture(tuesday, 11, sharma, aiml, r101).

% Wednesday
lecture(wednesday, 9, mehta, maths, r102).
lecture(wednesday, 10, roy, python, lab1).
lecture(wednesday, 11, gupta, dsa, r103).

% Thursday
lecture(thursday, 9, sharma, aiml, r101).
lecture(thursday, 10, verma, java, lab2).
lecture(thursday, 11, mehta, maths, r102).

% Friday
lecture(friday, 9, gupta, dsa, r103).
lecture(friday, 10, roy, python, lab1).
lecture(friday, 11, verma, java, lab2).

% Clauses (Rules)

% Find faculty teaching a subject
teaches(F, S) :- lecture(_, _, F, S, _).

% Find classroom for a subject
classroom(S, R) :- lecture(_, _, _, S, R).

% Goals
% ?- teaches(sharma, S).
% ?- teaches(F, python).
% ?- classroom(aiml, R).
% ?- lecture(monday, T, F, S, R).
% ?- lecture(D, T, F, maths, R).
% ?- lecture(D, T, F, S, lab1).
% ?- lecture(friday, 11, F, S, R).