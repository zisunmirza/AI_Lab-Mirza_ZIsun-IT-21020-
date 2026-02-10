import math

# --------------------------------
# Goal State
# --------------------------------
GOAL = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 0)
)

goal_pos = {}

# --------------------------------
# Build goal position map
# --------------------------------
def goal_map():
    for i in range(3):
        for j in range(3):
            goal_pos[GOAL[i][j]] = (i, j)

# --------------------------------
# Manhattan Distance
# --------------------------------
def calculate_manhattan(board):
    dist = 0
    for i in range(3):
        for j in range(3):
            val = board[i][j]
            if val != 0:
                gx, gy = goal_pos[val]
                dist += abs(i - gx) + abs(j - gy)
    return dist

# --------------------------------
# Find blank tile
# --------------------------------
def find_blank(board):
    for i in range(3):
        for j in range(3):
            if board[i][j] == 0:
                return i, j
    return -1, -1

# --------------------------------
# Print board
# --------------------------------
def print_board(board):
    for row in board:
        print(*row)
    print()

# --------------------------------
# Hill Climbing Solver
# --------------------------------
def solve_hill_climbing(start):
    current = start
    current_h = calculate_manhattan(current)
    moves = 0

    dx = [-1, 1, 0, 0]
    dy = [0, 0, -1, 1]

    print(f"Initial State (h={current_h}):")
    print_board(current)

    while True:
        if current_h == 0:
            print(f"Goal Reached in {moves} moves!")
            return

        x, y = find_blank(current)

        best_neighbor = None
        min_neighbor_h = math.inf

        # Generate neighbors
        for i in range(4):
            nx, ny = x + dx[i], y + dy[i]

            if 0 <= nx < 3 and 0 <= ny < 3:
                neighbor = [list(row) for row in current]
                neighbor[x][y], neighbor[nx][ny] = neighbor[nx][ny], neighbor[x][y]
                neighbor = tuple(tuple(row) for row in neighbor)

                h = calculate_manhattan(neighbor)

                if h < min_neighbor_h:
                    min_neighbor_h = h
                    best_neighbor = neighbor

        # Hill climbing condition (strict improvement)
        if min_neighbor_h < current_h:
            current = best_neighbor
            current_h = min_neighbor_h
            moves += 1

            print(f"Move {moves} (h={current_h}):")
            print_board(current)
        else:
            print(
                f"Stuck at Local Maximum. Lowest neighbor h={min_neighbor_h} "
                f"is not better than current h={current_h}"
            )
            print("Failure.")
            return

# --------------------------------
# Main
# --------------------------------
if __name__ == "__main__":
    start_state = (
        (1, 2, 3),
        (4, 0, 6),
        (7, 5, 8)
    )

    goal_map()
    print("Starting 8-Puzzle Solver (Hill Climbing)...\n")
    solve_hill_climbing(start_state)