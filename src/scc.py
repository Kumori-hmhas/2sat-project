def dfs(graph, start):
    visited = set()
    stack = [start]

    while stack:
        v = stack.pop()
        if v in visited:
            continue
        visited.add(v)
        stack.extend(graph[v])

    return visited

def finish_order(graph):
    visited = set()
    order = []

    def visit(v):
        visited.add(v)
        for u in graph[v]:
            if u not in visited:
                visit(u)
        order.append(v)

    for v in graph:
        if v not in visited:
            visit(v)

    return order

def reverse_graph(graph):
    rev = {v: [] for v in graph}

    for v in graph:
        for u in graph[v]:
            rev[u].append(v)

    return rev

def find_components(graph):
    order = finish_order(graph)
    rev = reverse_graph(graph)
    comp = {}
    number = 0

    for v in reversed(order):
        if v in comp:
            continue
        group = dfs(rev, v)
        for u in group:
            if u not in comp:
                comp[u] = number
        number += 1

    return comp




def solve_2sat(n, graph):
    """Повертає {k: True/False} або None, якщо формула нездійсненна."""
    comp = find_components(graph)

    result = {}
    for k in range(1, n + 1):
        if comp[k] == comp[-k]:
            return None
        result[k] = comp[k] > comp[-k]
    return result

def scc():
    path = input("Введіть шлях до файлу: ")
    parsed = read_cnf(path)

    if parsed is None:
        return None
    n, clauses = parsed

    result = solve_2sat(n, clauses)
    if result is None:
        print("UNSATISFIABLE: формула не має розв'язку")
        return None

    print("SATISFIABLE")
    for k in range(1, n + 1):
        print(f"x{k} = {result[k]}")


if __name__ == "__main__":
    g = {1: [2], 2: [3], 3: []}
    print(dfs(g, 1))
    print(dfs(g, 3))
    print(reverse_graph(g))
    print(find_components(g))
    print(scc())
