import sys

with open(sys.argv[1], "r") as f:
    inp = f.read()

def Part1():
    lines = [list(line) for line in inp.strip().split("\n")]

    for i in range(len(lines) - 1):
        for j in range(len(lines[i])):
            if lines[i][j] in ["|", "S"]:
                if lines[i+1][j] == ".":
                    lines[i+1][j] = "|"
                elif lines[i+1][j] == "^":
                    if j > 0:
                        lines[i+1][j-1] = "|"
                    if j < len(lines[i+1]) - 1:
                        lines[i+1][j+1] = "|"

    result = 0
    for i in range(len(lines)):
        for j in range(len(lines[i])):
            if lines[i][j] == "^" and i > 0 and lines[i-1][j] in ["|", "S"]:
                result += 1

    print(f"Part 1: {result}")

def Part2():
    lines = [list(line) for line in inp.strip().split("\n")]

    world_lines = [[0 for j in range(len(lines[0]))] for i in range(len(lines))]

    world_lines[0][lines[0].index("S")] = 1

    for i in range(len(lines) - 1):
        for j in range(len(lines[i])):
            if lines[i][j] in ["|", "S"]:
                if lines[i+1][j] in [".", "|"]:
                    lines[i+1][j] = "|"
                    world_lines[i+1][j] += world_lines[i][j]
                elif lines[i+1][j] == "^":
                    if j > 0:
                        lines[i+1][j-1] = "|"
                        world_lines[i+1][j-1] += world_lines[i][j]
                    if j < len(lines[i+1]) - 1:
                        lines[i+1][j+1] = "|"
                        world_lines[i+1][j+1] += world_lines[i][j]

    result = sum(world_lines[-1])

    print(f"Part 2: {result}")

Part1()
Part2()
