from math import log10, floor

with open("input.txt", "r") as f:
    inp = f.read()

pairs = [(lambda l: (int(l[0]), int(l[1])))(p.split("-")) for p in inp.strip().split(",")]

def f(n, d):
    r = []
    m = 1
    while True:
        p = 10**(floor(log10(m)) + 1)
        k = sum([m*p**i for i in range(d+1)])
        m += 1

        if k > n:
            return r

        r.append(k)

part1_result = 0
part2_result = 0
for p in pairs:
    part1_result += sum(f(p[1], 1)) - sum(f(p[0] - 1, 1))

    v = set()

    s = floor(log10(p[1]))

    for i in range(1, s+1):
        v |= set(f(p[1], i)) - set(f(p[0] - 1, i))

    part2_result += sum(list(v))

print(f"Part 1: {part1_result}")
print(f"Part 2: {part2_result}")
