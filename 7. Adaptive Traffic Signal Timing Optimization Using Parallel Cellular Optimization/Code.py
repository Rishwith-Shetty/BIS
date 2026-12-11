import random

def fitness(green_a):
    cycle = 60
    green_b = cycle - green_a

    red_a = cycle - green_a
    red_b = cycle - green_b

    arrival_a = 0.7
    arrival_b = 0.3

    wait_a = (red_a ** 2) / (2 * cycle)
    wait_b = (red_b ** 2) / (2 * cycle)

    return (arrival_a * wait_a + arrival_b * wait_b) / (arrival_a + arrival_b)


random.seed(42)

grid_size = 5
max_iterations = 50

grid = [
    [random.uniform(5, 55) for _ in range(grid_size)]
    for _ in range(grid_size)
]

best = min(
    [cell for row in grid for cell in row],
    key=fitness
)

for iteration in range(max_iterations):

    temp_grid = []

    for i in range(grid_size):
        new_row = []

        for j in range(grid_size):

            neighbors = [grid[i][j]]

            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:

                    ni = i + di
                    nj = j + dj

                    if (0 <= ni < grid_size and
                        0 <= nj < grid_size and
                        (di != 0 or dj != 0)):

                        neighbors.append(grid[ni][nj])

            best_neighbor = min(neighbors, key=fitness)

            new_value = (
                grid[i][j]
                + 0.5 * (best_neighbor - grid[i][j])
                + random.uniform(-2, 2)
            )

            new_value = max(5, min(55, new_value))

            if fitness(new_value) < fitness(grid[i][j]):
                new_row.append(new_value)
            else:
                new_row.append(grid[i][j])

        temp_grid.append(new_row)

    grid = temp_grid

    current_best = min(
        [cell for row in grid for cell in row],
        key=fitness
    )

    if fitness(current_best) < fitness(best):
        best = current_best

green_a = best
green_b = 60 - best

red_a = 60 - green_a
red_b = 60 - green_b

wait_a = red_a ** 2 / 120
wait_b = red_b ** 2 / 120

initial_wait = fitness(30)
optimized_wait = fitness(best)

improvement = (
    (initial_wait - optimized_wait) / initial_wait
) * 100

print("Cellular Automata - Traffic Signal Optimization")
print("----------------------------------------------")
print("Total Signal Cycle: 60 seconds")
print("Grid Size: 5 x 5")
print("Road A Traffic Share: 70%")
print("Road B Traffic Share: 30%")

print("\nOptimal Traffic Signal Timing")
print("Road A Green Time:", round(green_a, 2), "seconds")
print("Road A Red Time:", round(red_a, 2), "seconds")
print("Road B Green Time:", round(green_b, 2), "seconds")
print("Road B Red Time:", round(red_b, 2), "seconds")

print("\nPerformance Analysis")
print("Road A Waiting Time:", round(wait_a, 2), "seconds")
print("Road B Waiting Time:", round(wait_b, 2), "seconds")
print("Initial Average Waiting Time:", round(initial_wait, 2), "seconds")
print("Minimum Average Waiting Time:", round(optimized_wait, 2), "seconds")
print("Waiting Time Reduction:", round(improvement, 2), "%")
