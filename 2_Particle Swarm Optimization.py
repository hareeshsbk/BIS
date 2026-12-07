# ============================================================
# ALGORITHM : Particle Swarm Optimization (PSO)
# APPLICATION : Renewable Input Optimization
# ============================================================

"""
Sample Output:

Optimal Renewable Input = 50.01
Maximum Energy Output = 2500.00

(Note: Output may vary due to random initialization.)
"""

import random

# Fitness function (renewable energy output)
def fitness(x):
    return -(x - 50)**2 + 2500

num_particles = 10
iterations = 50
w = 0.5
c1 = 1.5
c2 = 1.5

# Initialize particles
position = [random.uniform(0, 100) for _ in range(num_particles)]
velocity = [random.uniform(-1, 1) for _ in range(num_particles)]

pbest = position[:]
gbest = max(position, key=fitness)

for _ in range(iterations):

    for i in range(num_particles):

        velocity[i] = (
            w * velocity[i]
            + c1 * random.random() * (pbest[i] - position[i])
            + c2 * random.random() * (gbest - position[i])
        )

        position[i] += velocity[i]

        if fitness(position[i]) > fitness(pbest[i]):
            pbest[i] = position[i]

    gbest = max(pbest, key=fitness)

print("Optimal Renewable Input =", round(gbest, 2))
print("Maximum Energy Output =", round(fitness(gbest), 2))