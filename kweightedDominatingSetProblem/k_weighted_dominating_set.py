from pulp import LpProblem, LpMinimize, lpSum, LpVariable, LpBinary,PULP_CBC_CMD

def solve_greedy(matrix, k):
    all_nodes = list(matrix.keys())

    coverage = {node: 0.0 for node in all_nodes}
    selected_set = set()

    active_targets = {node for node in all_nodes if coverage[node] < k}

    while active_targets:
        best_node = -1
        max_gain = -1.0

        for u in all_nodes:
            if u in selected_set:
                continue
            current_gain = 0.0
            neighbors = matrix.get(u, {})

            for v, weight in neighbors.items():
                if v in active_targets:
                    needed = k - coverage[v]
                    current_gain += min(weight, needed)

            if current_gain > max_gain:
                max_gain = current_gain
                best_node = u

        if best_node == -1 or max_gain <= 0:
            break

        selected_set.add(best_node)

        for v, weight in matrix.get(best_node, {}).items():
            if v in coverage:
                coverage[v] += weight
                if coverage[v] >= k:
                    active_targets.discard(v)

    return selected_set


def solve_ilp(matrix,k):
    all_nodes = set(matrix.keys())
    for neighbors in matrix.values():
        all_nodes.update(neighbors.keys())

    prob = LpProblem("Weighted_Dominating_Set", LpMinimize)

    x = {i: LpVariable(f"x_{i}", cat=LpBinary) for i in all_nodes}

    prob += lpSum(x.values())

    in_neighbors = {v: [] for v in all_nodes}
    for u, neighbors in matrix.items():
        for v, weight in neighbors.items():
            in_neighbors[v].append((u, weight))

    for v in all_nodes:
        prob += lpSum([weight * x[u] for u, weight in in_neighbors[v]]) >= k

    prob.solve(PULP_CBC_CMD(msg=False))

    return {i for i in all_nodes if x[i].varValue > 0.5}


if __name__ == '__main__':
    from generate_instances import load_instances
    l = load_instances(10,0.3)
    for g in l:
        print(g)
        s = solve_greedy(g,1.5)
        print(s,len(s))
        print(solve_ilp(g,1.5))
        print()


