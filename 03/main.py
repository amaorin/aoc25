import sys

with open(sys.argv[1], "r") as f:
    inp = f.read()

lines = inp.split()

def Part1():
    result = 0
    for line in lines:
        bats = [int(x) for x in line]

        max_val = 0
        for i, bat in enumerate(bats[:-1]):
            max_val = max(max_val, bat*10 + max(bats[i+1:]))

        result += max_val

    print(f"Part 1: {result}")

def Part2():
    result = 0
    for line in lines:
        bats = [int(x) for x in line]

        max_val = 0
        for i in range(len(bats)-11):
            val = bats[i]
            b = bats[i+1:]

            for j in range(1, 12):
                digit = max(b[:len(b) - (11 - j)])
                val = val*10 + digit

                b = b[b.index(digit)+1:]

            max_val = max(max_val, val)

        result += max_val

    print(f"Part 2: {result}")

Part1()
Part2()
