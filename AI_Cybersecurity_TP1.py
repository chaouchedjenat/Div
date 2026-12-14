# Part 1: Define the Graph and Heuristic

graph = {
    'S': {'A': 2, 'B': 4},
    'A': {'S': 2, 'C': 2, 'D': 5},
    'B': {'S': 4, 'D': 1},
    'C': {'A': 2, 'G': 5},
    'D': {'A': 5, 'B': 1, 'G': 3},
    'G': {'C': 5, 'D': 3}
}

h = {
    'S': 10,
    'A': 7,
    'B': 4,
    'C': 6,
    'D': 2,
    'G': 0
}

start = 'S'
goal = 'G'

# Question 1

print("Neighbors of S:", graph['S'])

# Question 2

def get_neighbors(node):
    return graph[node]

print("Neighbors of A:", get_neighbors('A'))

# Question 3

print("Is h(G) equal to 0?", h['G'] == 0)

# Part 2: Greedy Best-First Search

import heapq 

def greedy_best_first_search(graph, heuristic, start, goal):

    frontier = [(heuristic[start], start)]
    parent = {start: None}
    explored = set()
    expanded_count = 0

    while frontier:

        _, current = heapq.heappop(frontier)

        if current in explored:
            continue

        explored.add(current)
        expanded_count += 1

        if current == goal:
            path = []
            node = goal

            while node is not None:
                path.append(node)
                node = parent[node]

            path.reverse()
            return path, expanded_count

        for neighbor in graph[current]:

            if neighbor not in explored and neighbor not in parent:

                parent[neighbor] = current

                heapq.heappush(
                    frontier, (heuristic[neighbor], neighbor)
                )

    return None, expanded_count

    # Run Greedy Best-First Search

greedy_path, greedy_expanded = greedy_best_first_search(
    graph, h, start, goal
)

print("Greedy path:", greedy_path)
print("Expanded nodes:", greedy_expanded)

# Calculate the total cost of a path

def path_cost(graph, path):

    if not path:
        return float('inf')

    total = 0

    for u, v in zip(path, path[1:]):
        total += graph[u][v]

    return total

print("Greedy path cost:", path_cost(graph, greedy_path))

def a_star_search(graph, heuristic, start, goal):

    frontier = [(heuristic[start], 0, start)]

    parent = {start: None}

    g_cost = {start: 0}

    expanded = set()

    expanded_count = 0

    while frontier:

        f_current, current_g, current = heapq.heappop(frontier)

        if current_g != g_cost.get(current, float('inf')):
            continue

        if current in expanded:
            continue

        expanded.add(current)
        expanded_count += 1    

        if current == goal:
            path = []
            node = goal

            while node is not None:
                path.append(node)
                node = parent[node]

            path.reverse()

            return path, current_g, expanded_count
    
        for neighbor, edge_cost in graph[current].items():

            tentative_g = current_g + edge_cost

            if tentative_g < g_cost.get(neighbor, float('inf')):

                g_cost[neighbor] = tentative_g
                parent[neighbor] = current

                f_neighbor = tentative_g + heuristic[neighbor]

                heapq.heappush(
                    frontier, (f_neighbor, tentative_g, neighbor)
                )

    return None, float('inf'), expanded_count                        

astar_path, astar_cost, astar_expanded = a_star_search(
    graph, h, start, goal
)

print("A* path:", astar_path)
print("A* total cost:", astar_cost)
print("Expanded nodes:", astar_expanded)