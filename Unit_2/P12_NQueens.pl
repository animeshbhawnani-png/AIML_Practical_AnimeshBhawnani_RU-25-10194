% Name: Animesh Bhawnani
% ERP: RU-25-10194
% Question: Solve the N-Queens problem using backtracking to satisfy CSP constraints
% Description: Experiment 12: Implement the N-Queens problem in Prolog using backtracking, ensuring no two queens attack each other.

queens(N, Rows) :-
    numlist(1, N, Available),
    place(Available, [], Rows).

place([], _, []).
place(Available, Previous, [Row|Rest]) :-
    select(Row, Available, Remaining),
    safe(Row, Previous, 1),
    place(Remaining, [Row|Previous], Rest).

safe(_, [], _).
safe(Row, [Other|Rest], Distance) :-
    abs(Row - Other) =\= Distance,
    Next is Distance + 1,
    safe(Row, Rest, Next).

% ?- queens(4, Rows).
% ?- queens(8, Rows).
