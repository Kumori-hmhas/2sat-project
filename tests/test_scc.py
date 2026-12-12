import random

from warshall import find_assignment as warshall
from graph import build_graph
from solver_scc import find_assignment as scc


def test_same_answers():
    random.seed(7)
    for _ in range(300):
        n = random.randint(1, 30)
        clauses = []
        for _ in range(2 * n):
            a = random.randint(1, n) * random.choice([1, -1])
            b = random.randint(1, n) * random.choice([1, -1])
            clauses.append((a, b))
        answer1 = warshall(n, clauses) is not None
        answer2 = scc(build_graph(n, clauses)) is not None
        assert answer1 == answer2
