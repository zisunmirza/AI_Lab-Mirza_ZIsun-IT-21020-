# --------------------------------
# Move function (recursive)
# --------------------------------
def move(n, source, target, aux):
    if n == 1:
        print(f"Move disk from {source} to {target}")
    else:
        move(n - 1, source, aux, target)
        move(1, source, target, None)
        move(n - 1, aux, target, source)

# --------------------------------
# Hanoi entry function
# --------------------------------
def hanoi(n):
    move(n, "Left Tower", "Right Tower", "Center Tower")

# --------------------------------
# Main (initialization equivalent)
# --------------------------------
if __name__ == "__main__":
    hanoi(3)