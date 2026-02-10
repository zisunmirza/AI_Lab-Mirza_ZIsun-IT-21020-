import math

# --------------------------------
# Node structure for AND-OR graph
# --------------------------------
class Node:
    def __init__(self, name, heuristic):
        self.name = name
        self.cost = heuristic      # Estimated cost (heuristic initially)
        self.solved = False

        # Each element is an AND-option (list of child nodes)
        # Different lists represent OR choices
        self.children_options = []
        self.edge_costs = []       # Cost for each OR option

# --------------------------------
# Recursive cost calculation
# --------------------------------
def calculate_cost(node):
    # If already solved or leaf node
    if node.solved or not node.children_options:
        return node.cost

    best_cost = math.inf

    # Evaluate each OR option
    for i, option in enumerate(node.children_options):
        current_cost = node.edge_costs[i]

        # AND: sum of child costs
        for child in option:
            current_cost += calculate_cost(child)

        best_cost = min(best_cost, current_cost)

    node.cost = best_cost
    return best_cost

# --------------------------------
# AO* algorithm (simplified demo)
# --------------------------------
def ao_star(root):
    print(f"Expanding Node: {root.name} | Initial Heuristic: {root.cost}")

    min_cost = calculate_cost(root)

    print(f"Updated Cost for {root.name}: {min_cost}")
    root.solved = True

# --------------------------------
# Main
# --------------------------------
if __name__ == "__main__":

    # 1. Initialize nodes with heuristic values
    A = Node("A", 100)   # Start node
    B = Node("B", 6)
    C = Node("C", 12)
    D = Node("D", 10)
    E = Node("E", 4)
    F = Node("F", 4)

    # 2. Build AND–OR graph

    # A -> B  (OR option 1)
    A.children_options.append([B])
    A.edge_costs.append(1)

    # A -> C AND D (OR option 2)
    A.children_options.append([C, D])
    A.edge_costs.append(1)

    # B -> E AND F
    B.children_options.append([E, F])
    B.edge_costs.append(1)

    print("Starting AO* Search...\n")

    ao_star(A)

    print("\nFinal Cost of Optimal Solution:", A.cost)