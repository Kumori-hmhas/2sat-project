from graph import build_graph
from scc import find_components
from parser import read_cnf

def find_assignment(n, clauses):
    """Повертає {k: True/False} або None, якщо формула нездійсненна."""
    result = {}
    for k in range(1, n + 1):
        if clauses[k] == clauses[-k]:
            return None
        result[k] = clauses[k] > clauses[-k]
    return result


def check(clauses, assignment):
    def val(x):
        v = assignment[abs(x)]
        return v if x > 0 else not v
    for c in clauses:
        clause_true = False
        for x in c:
            if val(x):
                clause_true = True
                break
        if not clause_true:
            return False
    return True


def scc(parsed):
    if parsed is None:
        return None
    n, clauses = parsed

    graph = build_graph(n, clauses)
    clauses = find_components(graph)
    result = find_assignment(n, clauses)

    if result is None:
        print("UNSATISFIABLE: формула не має розв'язку")
        return None

    if not check(clauses, result):
        print("Помилка: знайдене присвоєння не задовольняє формулу")
        return None

    print("SATISFIABLE")
    for k in range(1, n + 1):
        print(f"x{k} = {result[k]}")
    return result


if __name__ == "__main__":
    path = input("Введіть шлях до файлу: ")
    scc(read_cnf(path))
    
