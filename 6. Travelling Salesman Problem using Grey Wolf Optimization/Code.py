import random

locations = {
    'A': (0, 0),
    'B': (2, 5),
    'C': (5, 2),
    'D': (6, 6),
    'E': (8, 3)
}

def fitness(route):
    route = ['A'] + route + ['A']
    distance = 0

    for i in range(len(route) - 1):
        x1, y1 = locations[route[i]]
        x2, y2 = locations[route[i + 1]]

        distance += ((x2-x1)**2 + (y2-y1)**2)**0.5

    return distance

num_wolves = 8
num_iterations = 30

wolves = [
    random.sample(['B', 'C', 'D', 'E'], 4)
    for _ in range(num_wolves)
]

best = min(wolves, key=fitness)[:]

for iteration in range(num_iterations):

    wolves.sort(key=fitness)

    alpha = wolves[0][:]
    beta = wolves[1][:]
    delta = wolves[2][:]

    for wolf in wolves:

        candidates = [alpha, beta, delta]
        new_wolf = random.choice(candidates)[:]

        if random.random() < 0.5:
            i, j = random.sample(range(4), 2)
            new_wolf[i], new_wolf[j] = new_wolf[j], new_wolf[i]

        wolf[:] = new_wolf

    current_best = min(wolves, key=fitness)

    if fitness(current_best) < fitness(best):
        best = current_best[:]

route = ['A'] + best + ['A']

print("Grey Wolf Optimization - Delivery Route")
print("--------------------------------------")
print("Starting Location: A")
print("Delivery Locations: B, C, D, E")
print("Ending Location: A")
print("Number of Wolves:", num_wolves)
print("Best Delivery Route:", " -> ".join(route))
print("Minimum Distance Found:", round(fitness(best), 2))
print("Total Locations Visited:", len(best))
