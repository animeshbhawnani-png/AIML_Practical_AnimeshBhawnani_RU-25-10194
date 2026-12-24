% Name: Animesh Bhawnani
% ERP: RU-25-10194
% Question: Implement the A* Search algorithm to find the optimal path using path cost and heuristic estimate
% Description: Experiment 8: Implement the A* Search algorithm in Prolog, combining path cost (g) and heuristic estimate (h) to find the optimal path.

edge(a,b,2).
edge(a,c,3).
edge(b,g,7).
edge(c,d,1).
edge(d,g,2).

h(a,5).
h(b,2).
h(c,3).
h(d,2).
h(g,0).

astar(Start, Path, Cost) :-
    h(Start, H),
    search([H-state(0,[Start])], Path, Cost).

search([_-state(G,[g|Rest])|_], Path, G) :-
    reverse([g|Rest], Path), !.
search([_-state(G,[Node|Rest])|Queue], Path, Cost) :-
    findall(F-state(NewG,[Next,Node|Rest]),
            (edge(Node, Next, W), NewG is G + W,
             h(Next, H), F is NewG + H), Children),
    append(Queue, Children, All),
    keysort(All, Sorted),
    search(Sorted, Path, Cost).

% ?- astar(a, Path, Cost).
