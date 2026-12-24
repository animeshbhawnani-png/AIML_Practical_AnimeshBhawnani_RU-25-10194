% Name: Animesh Bhawnani
% ERP: RU-25-10194
% Question: Implement Breadth-First Search (BFS) to find the shortest path in a graph
% Description: Experiment 6: Implement a graph traversal algorithm using Breadth-First Search (BFS) in Prolog to find the shortest path between two nodes.

edge(a,b).
edge(a,c).
edge(b,d).
edge(d,e).
edge(c,e).

bfs(Start, Goal, Path) :- search([[Start]], Goal, Path).

search([[Goal|Rest]|_], Goal, Path) :-
    reverse([Goal|Rest], Path), !.
search([[Node|Rest]|Queue], Goal, Path) :-
    findall([Next,Node|Rest],
            (edge(Node, Next), \+ member(Next, [Node|Rest])), Children),
    append(Queue, Children, NewQueue),
    search(NewQueue, Goal, Path).

% ?- bfs(a, e, Path).
