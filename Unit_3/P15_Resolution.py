# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Apply the Resolution Principle and Unification to prove a theorem in First Order Logic
# Description: Experiment 15: Write a Python program to apply the Resolution Principle and Unification to prove a theorem in First Order Logic.

# Each literal is (sign, predicate, argument). ?x is a variable.
rule = [("-", "Human", "?x"), ("+", "Mortal", "?x")]
fact = ("+", "Human", "Socrates")
negated_goal = ("-", "Mortal", "Socrates")


def unify(a, b):
    if a == b:
        return {}
    if a.startswith("?"):
        return {a: b}
    if b.startswith("?"):
        return {b: a}
    return None


def resolve(clause, unit):
    sign, name, value = unit
    for literal in clause:
        s, predicate, arg = literal
        if s == sign or predicate != name:
            continue
        binding = unify(arg, value)
        if binding is not None:
            print("Substitution:", binding)
            result = []
            for other in clause:
                if other != literal:
                    op, p, x = other
                    result.append((op, p, binding.get(x, x)))
            return result


derived = resolve(rule, fact)
print("Derived clause:", derived)
if derived is not None and resolve(derived, negated_goal) == []:
    print("Empty clause. Socrates is mortal.")
