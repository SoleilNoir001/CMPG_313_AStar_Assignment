import time
from A_star_search import astar, graph, weights, heuristic


def simulate_path(path, visit_order, tot_cost):
    print("\n🚚 Truck traveling...\n")

    for node in path:
        print(f"Car is now at: {node}")
        time.sleep(1)

    print("\nDestination reached!")

    print("\nVisited Order:", visit_order)
    print("Optimal Path:", path)
    print("Total Cost:", tot_cost)


start = "Disaneng"
goal = "Coligny"

path, visit_order, tot_cost = astar(graph, weights, heuristic, start, goal)

simulate_path(path, visit_order, tot_cost)