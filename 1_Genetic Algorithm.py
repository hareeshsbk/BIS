# ============================================================
# ALGORITHM : Genetic Algorithm (GA)
# APPLICATION : Logistics and Courier Route Optimization
# ============================================================

"""
Sample Output:

Best Route = [0, 1, 3, 2]
Minimum Distance = 80

(Note: Output may vary due to random initialization.)
"""

import random

# Distance matrix between delivery locations
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

POP_SIZE = 10
GENERATIONS = 50
MUTATION_RATE = 0.1

# Fitness = Total route distance
def fitness(route):
    total = 0

    for i in range(len(route) - 1):
        total += dist[route[i]][route[i + 1]]

    total += dist[route[-1]][route[0]]  # Return to start
    return total

# Initial population of routes
population = [
    random.sample(range(4), 4)
    for _ in range(POP_SIZE)
]

# GA iterations
for _ in range(GENERATIONS):

    population.sort(key=fitness)

    new_population = population[:2]  # Elite selection

    while len(new_population) < POP_SIZE:

        parent1, parent2 = random.sample(population[:5], 2)

        # Crossover
        cut = random.randint(1, 2)
        child = parent1[:cut]

        for city in parent2:
            if city not in child:
                child.append(city)

        # Mutation
        if random.random() < MUTATION_RATE:
            i, j = random.sample(range(4), 2)
            child[i], child[j] = child[j], child[i]

        new_population.append(child)

    population = new_population

best_route = min(population, key=fitness)

print("Best Route =", best_route)
print("Minimum Distance =", fitness(best_route))