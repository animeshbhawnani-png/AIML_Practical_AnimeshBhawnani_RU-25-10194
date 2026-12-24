% Name: Animesh Bhawnani
% ERP: RU-25-10194
% Question: Classify students as topper, average, and fail using rule-based reasoning
% Description: Experiment 5: Create a Prolog program for Student Performance Analysis that identifies toppers, average performers, and failed students using rules.

marks(animesh, 92).
marks(riya, 65).
marks(amit, 32).

performance(S, topper) :- marks(S, M), M >= 85.
performance(S, average) :- marks(S, M), M >= 40, M < 85.
performance(S, fail) :- marks(S, M), M < 40.

% ?- findall(S-Grade, performance(S, Grade), Results).
% ?- performance(amit, Grade).
