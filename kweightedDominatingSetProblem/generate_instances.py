def generate_graph(n, g, min_w=0.1, max_w=1.0):
    import random

    adj_dict = {i: {} for i in range(n)}

    for u in range(n):
        for v in range(n):
            if u == v: continue
            if random.random() < g:
                weight = round(random.uniform(min_w, max_w), 1)
                adj_dict[u][v] = weight
                adj_dict[v][u] = weight


    return adj_dict

def generate_formatted_graph(n, g,num_of_instances=100):
    file = open(f"graph_{n}n_{int(g*10)}g.txt", 'w')
    for _ in range(num_of_instances):
        file.write(str(generate_graph(n, g)) + "\n")
    file.close()

def load_instances(n: int, g: float):
    try:
        instance = open(f"graph_{n}n_{int(g*10)}g.txt", 'r')
    except FileNotFoundError:
        print(f"File graph_{n}n_{int(g*10)}g.txt not found")
        return  None
    r = []
    for i in instance:
        graph = eval(i.strip())
        s = set()
        for u in graph:
            if graph[u] == {}:
                s.add(u)
        for u in s:
            graph.pop(u)
        r.append(graph)
    return r

if __name__ == '__main__':
    generate_graph(10, 0.5)
    for line in load_instances(10,0.5):
        print(line)