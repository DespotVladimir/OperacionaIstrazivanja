import pulp
from typing import List

class Knapsack:
    def __init__(self, knapsack_weight: float,weights: List[float],*,knapsack_alpha : float = 1):
        self.weights = weights
        self.knapsack_weight = knapsack_weight
        self.length = len(self.weights)
        self.alpha = knapsack_alpha
        if knapsack_alpha == 1:
            self.alpha = knapsack_weight/sum(weights)

    def get_weight(self,n):
        return self.weights[n]

    def get_knapsack_weight(self):
        return self.knapsack_weight

    def __str__(self):
        return f"(W:{self.knapsack_weight},len:{self.length},a:{self.alpha})"

    def __repr__(self):
        return str(self)


def quicksort_descending(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    left = []
    middle = []
    right = []

    for x in arr:
        if x > pivot:
            left.append(x)
        elif x < pivot:
            right.append(x)
        else:
            middle.append(x)

    return quicksort_descending(left) + middle + quicksort_descending(right)

def solve_knapsack_by_max(knapsack: Knapsack):
    solution = []
    w = quicksort_descending(knapsack.weights)
    current_sum = 0
    for weight in w:
        current_sum += weight
        solution.append(weight)
        if current_sum >= knapsack.knapsack_weight:
            break
    return solution

def solve_knapsack_by_ilp(knapsack: Knapsack):
    weights = knapsack.weights
    n = knapsack.length
    W = knapsack.knapsack_weight


    model = pulp.LpProblem("CoverKnapsack", pulp.LpMinimize)
    x = [pulp.LpVariable(f"item_{i}", cat='Binary') for i in range(n)]
    model += pulp.lpSum(x), "Total_Items"

    model += pulp.lpSum(weights[i] * x[i] for i in range(n)) >= W, "Min_Capacity_Requirement"

    model.solve(pulp.PULP_CBC_CMD(msg=False))

    selected_indices = [i for i in range(n) if pulp.value(x[i]) == 1]
    selected_weights = [weights[i] for i in selected_indices]

    return selected_weights

def solve_knapsack_by_margin(knapsack: Knapsack):

    solution = []
    w = sorted(knapsack.weights,reverse=True)

    current_sum = 0.0
    W = knapsack.knapsack_weight
    while current_sum < W:
        chosen_idx = 0
        for i in range(len(w)):
            if current_sum + w[i] >= W:
                chosen_idx = i
            else:
                break

        val = w.pop(chosen_idx)
        current_sum += val
        solution.append(val)

    return solution

if __name__ == "__main__":
    kn = Knapsack(184.20750548649943,[74.5075898086143, 29.452534063655964, 93.41352913136181, 93.30474954786118, 77.73660842150558])

    from generate_instances import *
    l = load_instances()[50]
    for kn in l:

        m = solve_knapsack_by_ilp(kn)
        x = solve_knapsack_by_max(kn)
        #y = solve_knapsack_by_margin(kn)
        print(kn.knapsack_weight,end=" ")
        print(sorted(kn.weights))
        print("ILP\t|"+str(sum(m))+"\t| ",m)
        print("Max\t|"+str(sum(x))+"\t|",x)
        #print("Margin\t|"+str(sum(y))+"\t|",y)

        print()



