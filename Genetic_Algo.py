import random
import math

# -----------------------------
# 1. Delivery locations
# -----------------------------
locations = {
    "Warehouse": (0, 0),
    "A": (2, 6),
    "B": (5, 2),
    "C": (8, 7),
    "D": (6, 10),
    "E": (1, 9)
}

customers = ["A", "B", "C", "D", "E"]

# -----------------------------
# 2. Calculate distance
# -----------------------------
def distance(city1, city2):
    x1, y1 = locations[city1]
    x2, y2 = locations[city2]

    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


# -----------------------------
# 3. Calculate total route distance
# -----------------------------
def route_distance(route):
    total = 0

    # Start from warehouse
    current = "Warehouse"

    for city in route:
        total += distance(current, city)
        current = city

    # Return to warehouse
    total += distance(current, "Warehouse")

    return total


# -----------------------------
# 4. Fitness function
# -----------------------------
def fitness(route):
    return 1 / route_distance(route)


# -----------------------------
# 5. Create initial population
# -----------------------------
def create_population(size):
    population = []

    for _ in range(size):
        route = random.sample(customers, len(customers))
        population.append(route)

    return population


# -----------------------------
# 6. Selection
# -----------------------------
def selection(population):
    candidates = random.sample(population, 3)

    # Route with minimum distance wins
    return min(candidates, key=route_distance)


# -----------------------------
# 7. Crossover - Order Crossover
# -----------------------------
def crossover(parent1, parent2):

    size = len(parent1)

    start, end = sorted(random.sample(range(size), 2))

    child = [None] * size

    # Copy part of parent 1
    child[start:end + 1] = parent1[start:end + 1]

    # Fill remaining positions from parent 2
    remaining = [city for city in parent2 if city not in child]

    index = 0

    for i in range(size):
        if child[i] is None:
            child[i] = remaining[index]
            index += 1

    return child


# -----------------------------
# 8. Mutation
# -----------------------------
def mutation(route, mutation_rate=0.2):

    route = route.copy()

    if random.random() < mutation_rate:

        i, j = random.sample(range(len(route)), 2)

        # Swap two delivery locations
        route[i], route[j] = route[j], route[i]

    return route


# -----------------------------
# 9. Genetic Algorithm
# -----------------------------
def genetic_algorithm():

    population_size = 60
    generations = 100

    population = create_population(population_size)

    best_route = None

    for generation in range(generations):

        # Sort according to route distance
        population.sort(key=route_distance)

        # Keep the best route
        if best_route is None or \
           route_distance(population[0]) < route_distance(best_route):

            best_route = population[0].copy()

        # Keep the two best routes (elitism)
        new_population = population[:2]

        while len(new_population) < population_size:

            parent1 = selection(population)
            parent2 = selection(population)

            child = crossover(parent1, parent2)

            child = mutation(child)

            new_population.append(child)

        population = new_population

    return best_route


# -----------------------------
# 10. Run the algorithm
# -----------------------------

random.seed(42)

best_route = genetic_algorithm()

best_distance = route_distance(best_route)

print("===================================")
print("   COURIER ROUTE OPTIMIZATION")
print("===================================")

print("\nBest Delivery Route:")
print("Warehouse ->", " -> ".join(best_route), "-> Warehouse")

print("\nMinimum Distance:")
print(f"{best_distance:.2f} units")

print("\nCustomers:")
for customer in best_route:
    print("-", customer)
