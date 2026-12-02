from graph import build_graph


def reachability(graph):
    reach = {}
    for v in graph:
        reach[v] = set(graph[v])
    for k in graph:
        for i in graph:
            if k in reach[i]:
                reach[i].update(reach[k])
    return reach

def is_satisfiable(n, clauses):
    graph = build_graph(n, clauses)
    reach = reachability(graph)

    for i in range(1, n + 1):
        if -i in reach[i]:
            if i in reach[-i]:
                return False

    return True

def find_assignment(n, clauses):
    if not is_satisfiable(n, clauses):
        return None

    graph = build_graph(n, clauses)
    reach = reachability(graph)
    value = {}

    for i in range(1, n + 1):
        if i in value:
            continue
        if -i in reach[i]:
            x = -i
        elif i in reach[-i]:
            x = i
        else:
            x = i

        for j in [x] + list(reach[x]):
            if j > 0:
                value[j] = True
            else:
                value[abs(j)] = False

    return value


if __name__ == "__main__":
    print(find_assignment(3, [(1, 2), (-1, 2), (-2, 3)]))
    print(find_assignment(1, [(1,), (-1,)]))
    print(find_assignment(2, [(-1,), (1, 2)]))   