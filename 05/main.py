import sys

with open(sys.argv[1], "r") as f:
    inp = f.read()

spliti = inp.index("\n\n")
ranges = [[int(y) for y in x.split("-")] for x in inp[:spliti].strip().split()]
indexes = [int(x) for x in inp[spliti:].strip().split()]

def Part1():
    result = 0
    for idx in indexes:
        def is_fresh(idx):
            for rng in ranges:
                if idx >= rng[0] and idx <= rng[1]:
                    return True
            return False

        result += (1 if is_fresh(idx) else 0)

    print(f"Part 1: {result}")

def Part2():
    dranges = sorted(ranges)

    j = len(dranges)-1
    while j > 0:
        if dranges[j][0] <= dranges[j-1][1]:
            dranges[j-1][1] = max(dranges[j-1][1], dranges[j][1])
            dranges.pop(j)
        j -= 1

    result = 0
    for rng in dranges:
        result += rng[1] - rng[0] + 1

    print(f"Part 2: {result}")

Part1()
Part2()
