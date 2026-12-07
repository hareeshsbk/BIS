# ============================================================
# ALGORITHM : Ant Colony Optimization (ACO)
# APPLICATION : Best Bus Route Optimization
# ============================================================

"""
Sample Output:

Best Bus Route = [0, 1, 3, 2, 0]
Minimum Distance = 80

(Note: Output may vary due to random initialization.)
"""

import random

# Distance matrix between bus stops
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

num_ants = 10
iterations = 50

best_route = None
best_distance = float('inf')

for _ in range(iterations):

    for _ in range(num_ants):

        # Construct route
        route = random.sample(range(4), 4)

        # Calculate distance
        distance = 0
        for i in range(len(route) - 1):
            distance += dist[route[i]][route[i + 1]]

        distance += dist[route[-1]][route[0]]

        # Update best route
        if distance < best_distance:
            best_distance = distance
            best_route = route

print("Best Bus Route =", best_route + [best_route[0]])
print("Minimum Distance =", best_distance)