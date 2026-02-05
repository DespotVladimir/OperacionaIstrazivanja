import random
import time
import copy

class Individual:
    def __init__(self, node_ids, genes=None):
        self.node_ids = node_ids
        self.length = len(node_ids)
        self.genes = genes[:] if genes else [random.randint(0, 1) for _ in range(self.length)]
        self.obj = -1e9

    def evaluate(self, adj_dict, k_threshold, all_nodes):
        selected_nodes = {self.node_ids[i] for i in range(self.length) if self.genes[i] == 1}
        num_selected = len(selected_nodes)

        total_penalty = 0
        in_neighbors = {v: 0.0 for v in all_nodes}

        for u in selected_nodes:
            neighbors = adj_dict.get(u, {})
            for v, weight in neighbors.items():
                if v in in_neighbors:
                    in_neighbors[v] += weight

        for v in all_nodes:
            if in_neighbors[v] < k_threshold:
                total_penalty += (k_threshold - in_neighbors[v]) * 50

        self.obj = float(-(num_selected + total_penalty))

    def mutate(self, rate):
        for i in range(self.length):
            if random.random() < rate:
                self.genes[i] = 1 - self.genes[i]


class GeneticAlgorithm:
    def __init__(self, adj_dict, k_threshold, pop_size=50, generations=200, mutation_rate=0.1):
        self.adj_dict = adj_dict
        self.k = k_threshold
        self.all_nodes = set(adj_dict.keys())
        for neighbors in adj_dict.values():
            self.all_nodes.update(neighbors.keys())
        self.node_ids = sorted(list(self.all_nodes))

        self.pop_size = pop_size
        self.generations = generations
        self.mutation_rate = mutation_rate
        self.population = [Individual(self.node_ids) for _ in range(pop_size)]

    def run(self):
        start_time = time.time()

        for ind in self.population:
            ind.evaluate(self.adj_dict, self.k, self.all_nodes)

        for gen in range(self.generations):
            self.population.sort(key=lambda x: x.obj, reverse=True)

            new_pop = [copy.deepcopy(self.population[0]), copy.deepcopy(self.population[1])]

            while len(new_pop) < self.pop_size:
                p1 = self.selection()
                p2 = self.selection()

                cut = random.randint(1, len(self.node_ids) - 1)
                child_genes = p1.genes[:cut] + p2.genes[cut:]

                child = Individual(self.node_ids, child_genes)
                child.mutate(self.mutation_rate)
                child.evaluate(self.adj_dict, self.k, self.all_nodes)
                new_pop.append(child)

            self.population = new_pop

        best = max(self.population, key=lambda ind: ind.obj)
        selected_nodes = {self.node_ids[i] for i in range(len(best.genes)) if best.genes[i] == 1}
        return selected_nodes, time.time() - start_time

    def selection(self):
        competitors = random.sample(self.population, 3)
        return max(competitors, key=lambda x: x.obj)
