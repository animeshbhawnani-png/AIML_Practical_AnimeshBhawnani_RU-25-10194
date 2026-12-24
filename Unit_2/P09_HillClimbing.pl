% Name: Animesh Bhawnani
% ERP: RU-25-10194
% Question: Implement Hill Climbing for optimization problems
% Description: Experiment 9: Implement the Hill Climbing Algorithm to find the optimum solution for a numerical optimization problem.

score(X, Y) :- Y is 25 - (X - 5)^2.

hill(X, Best) :-
    score(X, Y),
    L is X - 1, R is X + 1,
    score(L, Left), score(R, Right),
    ( Left > Y -> hill(L, Best)
    ; Right > Y -> hill(R, Best)
    ; Best = X
    ).

% ?- hill(0, X), score(X, Y).
