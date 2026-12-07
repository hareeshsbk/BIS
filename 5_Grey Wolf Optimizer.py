# ============================================================
# ALGORITHM : Grey Wolf Optimizer (GWO)
# APPLICATION : Solar Photovoltaic Maximum Power Point Tracking (MPPT)
# ============================================================

"""
Sample Output:

Optimal Duty Cycle = 0.75
Maximum Power = 1000.00 W

(Note: Output may vary due to random initialization.)
"""

import random

# Fitness function (simulated PV power output)
def fitness(x):
    return -(x - 0.75) ** 2 * 1000 + 1000

num_wolves = 10
iterations = 50

# Initialize wolves (duty cycle values)
wolves = [random.uniform(0, 1) for _ in range(num_wolves)]

for _ in range(iterations):

    # Sort wolves by fitness
    wolves.sort(key=fitness, reverse=True)

    alpha = wolves[0]
    beta = wolves[1]
    delta = wolves[2]

    # Update positions
    for i in range(num_wolves):

        wolves[i] = (wolves[i] + alpha + beta + delta) / 4

        # Keep value within range [0,1]
        wolves[i] = max(0, min(1, wolves[i]))

best = max(wolves, key=fitness)

print("Optimal Duty Cycle =", round(best, 2))
print("Maximum Power =", round(fitness(best), 2), "W")