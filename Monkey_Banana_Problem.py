# --------------------------------
# State representation:
# state(MonkeyPos, MonkeyHeight, BananaPos, HasBanana)
# MonkeyHeight: 'onfloor' or 'onbox'
# HasBanana: 'hasnot' or 'has'
# --------------------------------

def move(state, action):
    monkey_pos, monkey_height, banana_pos, has = state

    # Grasp the banana (on box and at banana location)
    if action == "grasp" and monkey_height == "onbox" and monkey_pos == banana_pos:
        return (monkey_pos, monkey_height, banana_pos, "has")

    # Climb on box
    if action == "climb" and monkey_height == "onfloor":
        return (monkey_pos, "onbox", banana_pos, has)

    # Drag box
    if action.startswith("drag") and monkey_height == "onfloor":
        _, target_pos = action.split("(")[1][:-1].split(",")  # drag(P1,P2)
        return (target_pos.strip(), "onfloor", target_pos.strip(), has)

    # Walk
    if action.startswith("walk") and monkey_height == "onfloor":
        _, target_pos = action.split("(")[1][:-1].split(",")  # walk(P1,P2)
        # Box stays same
        return (target_pos.strip(), "onfloor", banana_pos, has)

    return None  # Invalid move

# --------------------------------
# All possible moves for a state
# --------------------------------
def possible_moves(state):
    monkey_pos, monkey_height, banana_pos, has = state
    moves = []

    # Grasp
    if monkey_height == "onbox" and monkey_pos == banana_pos and has == "hasnot":
        moves.append("grasp")

    # Climb
    if monkey_height == "onfloor":
        moves.append("climb")

    # Drag box to other positions
    for pos in ["middle", "atdoor", "atwindow"]:
        if pos != monkey_pos and monkey_height == "onfloor":
            moves.append(f"drag({monkey_pos},{pos})")

    # Walk to other positions
    for pos in ["middle", "atdoor", "atwindow"]:
        if pos != monkey_pos and monkey_height == "onfloor":
            moves.append(f"walk({monkey_pos},{pos})")

    return moves

# --------------------------------
# Recursive goal check
# --------------------------------
def canget(state, visited=None):
    if visited is None:
        visited = set()

    # If monkey already has banana
    if state[3] == "has":
        return True

    # Avoid cycles
    if state in visited:
        return False
    visited.add(state)

    # Try all possible moves
    for action in possible_moves(state):
        next_state = move(state, action)
        if next_state and canget(next_state, visited):
            return True

    return False

# --------------------------------
# Main
# --------------------------------
if __name__ == "__main__":
    # Initial state: state(MonkeyPos, MonkeyHeight, BananaPos, HasBanana)
    start_state = ("atdoor", "onfloor", "atwindow", "hasnot")

    if canget(start_state):
        print("Yes, the monkey can get the banana!")
    else:
        print("No, the monkey cannot get the banana.")