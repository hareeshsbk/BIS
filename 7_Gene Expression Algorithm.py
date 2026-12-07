# ============================================================
# ALGORITHM : Gene Expression Algorithm (GEA)
# APPLICATION : Dynamic and Auto-Inducible Control
# ============================================================

"""
Sample Output:

Best Gene Sequence = 74.98
Maximum Control Efficiency = 1000.00

(Note: Output may vary due to random initialization.)
"""

import random

# Fitness function (simulated control efficiency)
def fitness(gene):
    return -(gene - 75) ** 2 + 1000

POP_SIZE = 10
GENERATIONS = 50
MUTATION_RATE = 0.1

# Initialize population (gene sequences)
population = [random.uniform(0, 100) for _ in range(POP_SIZE)]

for _ in range(GENERATIONS):

    # Selection
    population.sort(key=fitness, reverse=True)
    new_population = population[:2]

    # Crossover and Mutation
    while len(new_population) < POP_SIZE:

        p1, p2 = random.sample(population[:5], 2)

        child = (p1 + p2) / 2

        if random.random() < MUTATION_RATE:
            child += random.uniform(-5, 5)

        new_population.append(child)

    population = new_population

# Gene Expression (decode best gene into solution)
best_gene = max(population, key=fitness)

print("Best Gene Sequence =", round(best_gene, 2))
print("Maximum Control Efficiency =", round(fitness(best_gene), 2))