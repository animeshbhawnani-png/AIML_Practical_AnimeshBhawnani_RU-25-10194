% Name: Animesh Bhawnani
% ERP: RU-25-10194
% Question: Solve an optimization problem using Simulated Annealing to escape local optima
% Description: Experiment 10: Implement Simulated Annealing in Prolog and compare its ability to escape local optima against plain Hill Climbing.

score(X, Y) :- nth0(X, [1,4,3,6,9,5], Y).

neighbor(X, N) :-
    member(Step, [-1,1]),
    N is X + Step,
    between(0, 5, N).

hill(X, Best) :-
    score(X, Y),
    ( neighbor(X, N), score(N, Z), Z > Y ->
        hill(N, Best)
    ; Best = X
    ).

anneal(_, T, Best, Best) :- T < 0.01, !.
anneal(X, T, Best, Result) :-
    findall(N, neighbor(X, N), Choices),
    random_member(Candidate, Choices),
    score(X, Y), score(Candidate, Z),
    ( random_float < exp((Z-Y)/T) -> Next = Candidate ; Next = X ),
    score(Best, Top),
    ( Z > Top -> NewBest = Candidate ; NewBest = Best ),
    Cooler is T * 0.97,
    anneal(Next, Cooler, NewBest, Result).

compare_search :-
    set_random(seed(42)),
    hill(0, H), score(H, A),
    anneal(0, 5, 0, S), score(S, B),
    format('Hill climbing: x=~w score=~w~nAnnealing: x=~w score=~w~n', [H,A,S,B]).

% ?- compare_search.
