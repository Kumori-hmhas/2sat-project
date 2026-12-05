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


if __name__ == "__main__":
    g = {1: [2], 2: [3], 3: []}
    print(dfs(g, 1))
    print(dfs(g, 3))
    print(reverse_graph(g))
    print(find_components(g))
