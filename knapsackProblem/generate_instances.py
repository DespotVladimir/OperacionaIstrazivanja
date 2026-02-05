def generate_instances() -> None:

    from typing import TextIO
    from random import randint, random

    def generate_n(file: TextIO, num_of_items: int, *, num_of_instances: int = 100) -> None:
        for i in range(num_of_instances):
            alpha =  randint(5, 8)/10
            weights = [randint(1, 100) + random() for _ in range(num_of_items)]
            w = sum(weights) * alpha
            file.write(f"({w},{weights},{alpha})\n")

    written_file = open("knapsack.txt", "w")
    generate_n(written_file, 5)
    generate_n(written_file,10)
    generate_n(written_file, 50)
    generate_n(written_file, 100)
    generate_n(written_file, 1000)
    generate_n(written_file, 5000)
    generate_n(written_file, 10000)
    generate_n(written_file, 50000)
    generate_n(written_file, 100000)
    generate_n(written_file, 1000000)


    written_file.close()

def load_instances():

    ## Returns dict of {num_of_items:List[Knapsack]}

    from knapsack import Knapsack as Knap
    file = open("knapsack.txt", "r")
    ha = dict()
    for line in file:
        coup = eval(line.strip())
        instance = Knap(coup[0], coup[1],knapsack_alpha=coup[2])
        ha.setdefault(len(instance.weights), []).append(instance)
    return ha



if __name__ == '__main__':
    generate_instances()
    #load_instances()