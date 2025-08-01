'''
NAME : ABIL BIJU
CLASS : S7 DS
EXPERIMENT NAME: DISTANCE VECTOR ROUTING
DATE: 01/08/2025
'''

INF = float('inf')

n = int(input("Enter the number of nodes: "))
nodes = []

for i in range(n):
    nodes.append(input(f"Enter the name of node {i+1}: "))

cost = [[0 if i == j else INF for j in range(n)] for i in range(n)]

for i in range(n):
    for j in range(i + 1, n):
        val = input(f"Enter the cost from {nodes[i]} to {nodes[j]} (or 'inf'): ")
        if val.lower() == 'inf':
            c = INF
        else:
            c = float(val)
        cost[i][j] = c
        cost[j][i] = c  

print("\nCost Matrix:")
for i in range(n):
    print(f"{nodes[i]}: {cost[i]}")

distance_vector = [list(row) for row in cost]
next_hop = [[j if cost[i][j] != INF and i != j else None for j in range(n)] for i in range(n)]

def distance_vector_routing():
    updated = True
    iterations = 0
    while updated:
        iterations += 1
        print(f"\nIteration {iterations}:")
        updated = False
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if distance_vector[i][j] > cost[i][k] + distance_vector[k][j]:
                        distance_vector[i][j] = cost[i][k] + distance_vector[k][j]
                        next_hop[i][j] = k
                        updated = True
        print_tables()

def print_tables():
    for i in range(n):
        print(f"\nRouting table for {nodes[i]}:")
        print("Destination\tCost\tNext Hop")
        for j in range(n):
            nh = nodes[next_hop[i][j]] if next_hop[i][j] is not None else '-'
            cost_display = 'inf' if distance_vector[i][j] == INF else distance_vector[i][j]
            print(f"{nodes[j]}\t\t{cost_display}\t{nh}")

distance_vector_routing()
