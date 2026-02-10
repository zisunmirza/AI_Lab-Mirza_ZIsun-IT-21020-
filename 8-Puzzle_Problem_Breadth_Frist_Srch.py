from collections import deque

# --------------------------------
# Goal State
# --------------------------------
GOAL = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 0)
)

# --------------------------------
# Find blank (0) position
# --------------------------------
def find_blank(board):
    for i in range(3):
        for j in range(3):
            if board[i][j] == 0:
                return i, j
    return -1, -1

# --------------------------------
# BFS Solver
# --------------------------------
def solve_8_puzzle(start):
    # Queue stores (moves, board)
    q = deque()
    visited = set()
    parent = {}

    q.append((0, start))
    visited.add(start)

    dx = [-1, 1, 0, 0]
    dy = [0, 0, -1, 1]

    while q:
        current_g, current = q.popleft()

        # Goal check
        if current == GOAL:
            print(f"Goal Reached in {current_g} moves!\n")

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

        # Generate neighbors
        for i in range(4):
            nx, ny = x + dx[i], y + dy[i]

            if 0 <= nx < 3 and 0 <= ny < 3:
                new_board = [list(row) for row in current]
                new_board[x][y], new_board[nx][ny] = new_board[nx][ny], new_board[x][y]
                new_board = tuple(tuple(row) for row in new_board)

                if new_board not in visited:
                    visited.add(new_board)
                    parent[new_board] = current
                    q.append((current_g + 1, new_board))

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

    print("Starting 8-Puzzle Solver...\n")
    solve_8_puzzle(start_state)