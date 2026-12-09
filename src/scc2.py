def solve_2sat(n, comp):
    """Повертає {k: True/False} або None, якщо формула нездійсненна."""

    result = {}
    for k in range(1, n + 1):
        if comp[k] == comp[-k]:
            return None
        result[k] = comp[k] > comp[-k]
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

    result = solve_2sat(n, clauses)
    if result is None:
        print("UNSATISFIABLE: формула не має розв'язку")
        return None

    if not check(clauses, result):
        print("Помилка: знайдене присвоєння не задовольняє формулу")
        return None

    print("SATISFIABLE")
    for k in range(1, n + 1):
        print(f"x{k} = {result[k]}")


if __name__ == "__main__":
    scc()
