import sys

with open(sys.argv[1], "r") as f:
    inp = f.read()

def Part1():
    reds = [[int(x) for x in line.split(",")] for line in inp.strip().split("\n")]

    maxa = 0
    for i in range(len(reds) - 1):
        for j in range(i+1, len(reds)):
            a = (abs(reds[j][0] - reds[i][0]) + 1) * (abs(reds[j][1] - reds[i][1]) + 1)
            maxa = max(maxa, a)

    result = maxa
    print(f"Part 1: {result}")

def Part2():
    reds = [[int(x) for x in line.split(",")] for line in inp.strip().split("\n")]

    maxa = []
    for i in range(len(reds) - 1):
        for j in range(i+1, len(reds)):
            a = (abs(reds[j][0] - reds[i][0]) + 1) * (abs(reds[j][1] - reds[i][1]) + 1)
            maxa.append([i, j, a])

    maxa.sort(key = lambda a: -a[2])

    for i, j, a in maxa:
        

    result = 0
    print(f"Part 2: {result}")

Part1()
Part2()
