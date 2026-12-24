% Name: Animesh Bhawnani
% ERP: RU-25-10194
% Question: Implement Greedy Best-First Search using a heuristic function to find a path in a graph
% Description: Experiment 7: Implement Greedy Best-First Search in Prolog, using a heuristic function to guide node expansion toward the goal.

edge(a,b).
edge(a,c).
edge(b,g).
edge(c,d).
edge(d,g).

% Estimated distance to g
h(a,2).
h(b,1).
h(c,2).
h(d,1).
h(g,0).

greedy(Start, Path) :-
    h(Start, H),
    search([H-[Start]], Path).

search([_-[g|Rest]|_], Path) :- reverse([g|Rest], Path), !.
search([_-[Node|Rest]|Queue], Path) :-
    findall(H-[Next,Node|Rest],
            (edge(Node, Next), h(Next, H)), Children),
    append(Queue, Children, All),
    keysort(All, Sorted),
    search(Sorted, Path).

% ?- greedy(a, Path).
