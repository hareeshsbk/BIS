# ============================================================
# ALGORITHM : Cuckoo Search (CS)
# APPLICATION : Warehouse Robot Path Optimization
# ============================================================

"""
Sample Output:

Best Robot Position = 25.03
Maximum Efficiency = 1000.00

(Note: Output may vary due to random initialization.)
"""

import random

# Fitness function (robot efficiency)
def fitness(x):
    return -(x - 25) ** 2 + 1000

num_nests = 10
iterations = 50
discovery_rate = 0.25

# Initialize nests (robot positions)
nests = [random.uniform(0, 50) for _ in range(num_nests)]

for _ in range(iterations):

    # Generate new solutions using Levy-like random flight
    for i in range(num_nests):

        new_pos = nests[i] + random.uniform(-5, 5)

        if fitness(new_pos) > fitness(nests[i]):
            nests[i] = new_pos

    # Abandon worst nests
    nests.sort(key=fitness)

    for i in range(int(discovery_rate * num_nests)):
        nests[i] = random.uniform(0, 50)

best = max(nests, key=fitness)

print("Best Robot Position =", round(best, 2))
print("Maximum Efficiency =", round(fitness(best), 2))