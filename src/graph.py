def build_graph(n, clauses):
    graph = {}
    for i in range(1, n + 1):
        graph[i] = []
        graph[-i] = []
    for clause in clauses:
        if len(clause) == 1:
            a = b = clause[0]
        else:
            a, b = clause
        graph[-a].append(b)
        graph[-b].append(a)
    return graph
