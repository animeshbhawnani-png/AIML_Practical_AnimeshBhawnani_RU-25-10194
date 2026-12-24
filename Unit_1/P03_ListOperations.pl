% Name: Animesh Bhawnani
% ERP: RU-25-10194
% Question: Perform append, reverse, member search, and list length operations
% Description: Experiment 3: Write a Prolog program to perform list manipulation operations (appending two lists, reversing a list, and searching for an element).

my_append([], L, L).
my_append([H|T], L, [H|Rest]) :- my_append(T, L, Rest).

my_reverse([], []).
my_reverse([H|T], Result) :-
    my_reverse(T, R),
    my_append(R, [H], Result).

my_member(X, [X|_]).
my_member(X, [_|T]) :- my_member(X, T).

my_length([], 0).
my_length([_|T], N) :-
    my_length(T, M),
    N is M + 1.

% ?- my_append([1,2], [3,4], L).
% ?- my_reverse([1,2,3], R).
% ?- my_member(2, [1,2,3]).
% ?- my_length([1,2,3], N).
