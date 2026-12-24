% Name: Animesh Bhawnani
% ERP: RU-25-10194
% Question: Implement arithmetic operations, Factorial, and Fibonacci Series using recursion
% Description: Experiment 2: Implement a Prolog program to demonstrate basic arithmetic operations, finding the Factorial of a number, and generating the Fibonacci series.

arithmetic(A, B, Sum, Difference, Product, Quotient) :-
    Sum is A + B,
    Difference is A - B,
    Product is A * B,
    Quotient is A / B.

factorial(0, 1).
factorial(N, F) :-
    N > 0,
    M is N - 1,
    factorial(M, Smaller),
    F is N * Smaller.

fibonacci(N, Series) :- fib(N, 0, 1, Series).

fib(0, _, _, []).
fib(N, A, B, [A|Rest]) :-
    N > 0,
    Next is A + B,
    M is N - 1,
    fib(M, B, Next, Rest).

% ?- arithmetic(10, 2, S, D, P, Q).
% ?- factorial(5, F).
% ?- fibonacci(8, Series).
