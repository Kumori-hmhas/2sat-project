import random

from warshall import find_assignment


def is_true(x, values):
    """Чи правдиве одне число з умови."""
    if x > 0:
        return values[x]
    else:
        return not values[-x]


def satisfies(clauses, values):
    """Чи виконуються всі умови."""
    for clause in clauses:
        a = clause[0]
        b = clause[-1]
        if not is_true(a, values) and not is_true(b, values):
            return False
    return True


def test_satisfiable():
    clauses = [(1, 2), (-1, 2)]
    result = find_assignment(2, clauses)
    assert result is not None
    assert satisfies(clauses, result)


def test_unsat():
    assert find_assignment(1, [(1,), (-1,)]) is None


def test_single_literal():
    clauses = [(1,), (-1, 2)]
    result = find_assignment(2, clauses)
    assert result is not None
    assert satisfies(clauses, result)


def test_empty_formula():
    assert find_assignment(0, []) is not None


def test_random():
    random.seed(42)
    for _ in range(300):
        n = random.randint(1, 10)
        clauses = []
        for _ in range(2 * n):
            a = random.randint(1, n) * random.choice([1, -1])
            b = random.randint(1, n) * random.choice([1, -1])
            clauses.append((a, b))
        result = find_assignment(n, clauses)
        if result is not None:
            assert satisfies(clauses, result)
