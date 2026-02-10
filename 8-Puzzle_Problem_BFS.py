import heapq

# --------------------------------
# Type alias (conceptual)
# Board = list[list[int]]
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
# Manhattan Distance Heuristic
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
# Find blank (0)
# --------------------------------
def find_blank(board):
    for i in range(3):
        for j in range(3):
            if board[i][j] == 0:
                return i, j
    return -1, -1

# --------------------------------
# Solve 8-Puzzle (Greedy Best-First)
# --------------------------------
def solve_8_puzzle(start):
    # Priority Queue: (h, g, board)
    pq = []
    visited = set()
    parent = {}

    start_h = calculate_manhattan(start)
    heapq.heappush(pq, (start_h, 0, start))
    visited.add(start)

    dx = [-1, 1, 0, 0]
    dy = [0, 0, -1, 1]

    while pq:
        h, g, current = heapq.heappop(pq)

        if current == GOAL:
            print(f"Goal Reached in {g} moves!\n")

            # Reconstruct path
            path = []
            curr = GOAL
            while curr != start:
                path.append(curr)
                curr = parent[curr]
            path.append(start)
            path.reverse()

            for step in path:
                for row in step:
                    print(*row)
                print()
            return

        x, y = find_blank(current)

        for i in range(4):
            nx, ny = x + dx[i], y + dy[i]

            if 0 <= nx < 3 and 0 <= ny < 3:
                # Convert tuple → list → tuple (to modify safely)
                new_board = [list(row) for row in current]
                new_board[x][y], new_board[nx][ny] = new_board[nx][ny], new_board[x][y]
                new_board = tuple(tuple(row) for row in new_board)

                if new_board not in visited:
                    visited.add(new_board)
                    parent[new_board] = current

                    new_g = g + 1
                    new_h = calculate_manhattan(new_board)

                    # Greedy: priority ONLY on heuristic
                    heapq.heappush(pq, (new_h, new_g, new_board))

    print("Unsolvable puzzle.")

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
    print("Starting 8-Puzzle Solver (Best-First)...\n")
    solve_8_puzzle(start_state)