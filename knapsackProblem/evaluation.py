from typing import Callable, Iterable
from knapsack import *
from knapsackProblem import knapsack
import time


def evaluate_solution(function: Callable, knapsack: Knapsack):
    start_time=time.time()
    sol = function(knapsack)
    elapsed_time=time.time()-start_time
    total_sum=sum(sol)
    return elapsed_time,total_sum-knapsack.knapsack_weight,len(sol)

def average_of_instances(function: Callable, instances: Iterable[Knapsack]):
    avg_time = 0.0
    avg_weight_diff = 0.0
    i=0
    for instance in instances:
        result = evaluate_solution(function, instance)
        avg_time += result[0]
        avg_weight_diff += result[1]
        i+=1
    return avg_time/i, avg_weight_diff/i

if __name__ == "__main__":
    from generate_instances import load_instances

    instances = load_instances()

    print("Max: ")
    print("10:\t\t", average_of_instances(knapsack.solve_knapsack_by_max, instances[10]))
    print("50:\t\t", average_of_instances(knapsack.solve_knapsack_by_max, instances[50]))
    print("100:\t", average_of_instances(knapsack.solve_knapsack_by_max, instances[100]))
    print("1000:\t", average_of_instances(knapsack.solve_knapsack_by_max, instances[1000]))
    print("5000:\t", average_of_instances(knapsack.solve_knapsack_by_max, instances[5000]))
    print("10000:\t", average_of_instances(knapsack.solve_knapsack_by_max, instances[10000]))
    print("50000:\t", average_of_instances(knapsack.solve_knapsack_by_max, instances[50000]))
    print("100000:\t", average_of_instances(knapsack.solve_knapsack_by_max, instances[100000]))
    print("1000000:\t", average_of_instances(knapsack.solve_knapsack_by_max, instances[1000000]))
    print("ILP: ")
    print("10:\t\t", average_of_instances(knapsack.solve_knapsack_by_ilp, instances[10]))
    print("50:\t\t", average_of_instances(knapsack.solve_knapsack_by_ilp, instances[50]))
    print("100:\t", average_of_instances(knapsack.solve_knapsack_by_ilp, instances[100]))
    print("1000:\t", average_of_instances(knapsack.solve_knapsack_by_ilp, instances[1000]))
    print("5000:\t", average_of_instances(knapsack.solve_knapsack_by_ilp, instances[5000]))
    print("10000:\t", average_of_instances(knapsack.solve_knapsack_by_max, instances[10000]))
    print("50000:\t", average_of_instances(knapsack.solve_knapsack_by_max, instances[50000]))
    print("100000:\t", average_of_instances(knapsack.solve_knapsack_by_max, instances[100000]))
    print("1000000:\t", average_of_instances(knapsack.solve_knapsack_by_max, instances[1000000]))

    #print("Margin: ")
    #print("5:\t\t", average_of_instances(knapsack.solve_knapsack_by_margin, instances[5]))
    #print("10:\t\t", average_of_instances(knapsack.solve_knapsack_by_margin, instances[10]))
    #print("100:\t", average_of_instances(knapsack.solve_knapsack_by_margin, instances[100]))
    #print("10000:\t", average_of_instances(knapsack.solve_knapsack_by_margin, instances[10000]))
    #print("5000:\t", average_of_instances(knapsack.solve_knapsack_by_margin, instances[5000]))
