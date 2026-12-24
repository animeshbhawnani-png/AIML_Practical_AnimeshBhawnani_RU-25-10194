% Name: Animesh Bhawnani
% ERP: RU-25-10194
% Question: Represent a Map-Coloring problem as a CSP and solve it using backtracking search
% Description: Experiment 11: Represent the Map-Coloring problem in Prolog as a CSP and solve it using backtracking search.

color(red).
color(green).
color(blue).

% Neighboring regions: AB, AC, BC, BD, CD
map_colors(A, B, C, D) :-
    color(A),
    color(B), B \= A,
    color(C), C \= A, C \= B,
    color(D), D \= B, D \= C.

% ?- map_colors(A, B, C, D).
