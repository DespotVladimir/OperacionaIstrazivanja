from typing import Callable, Iterable
from k_weighted_dominating_set import *
import time


def evaluate_solution(function: Callable, graph: dict,k):
    start_time=time.time()
    function(graph,k)
    elapsed_time=time.time()-start_time
    return elapsed_time

def average_of_instances(instances: Iterable[dict],k):
    avg_time_ilp = 0.0
    avg_time_greedy = 0.0
    i=0
    optimal=0
    for instance in instances:
        start_time = time.time()
        result_greedy = solve_greedy(instance,k)
        avg_time_greedy += time.time() - start_time
        start_time = time.time()
        result_ilp = solve_ilp(instance,k)
        avg_time_ilp += time.time() - start_time
        if len(result_greedy) == len(result_ilp) or result_ilp == set():
            optimal += 1

        i+=1
    return {"time_ilp":avg_time_ilp/i,"time_greedy":avg_time_greedy/i,"greedy_optimal":optimal/i}

if __name__ == "__main__":
    from generate_instances import load_instances

    ins = ((10,0.1),(10,0.3),(10,0.5),(50,0.1),(50,0.3),(50,0.5),(100,0.1),(100,0.3),(100,0.5))
    for n,g in ins:
        instances = load_instances(n,g)
        print(f"{n},{g}:")
        print("K=1.5",average_of_instances(instances, 1.5))
        print("K=3",average_of_instances(instances, 3))
        print("K=5",average_of_instances(instances, 5))



