import sys

with open(sys.argv[1], "r") as f:
    inp = f.read()

verts = [[int(x) for x in line.split(",")] for line in inp.strip().split("\n")]

edges = []
for i in range(len(verts) - 1):
    for j in range(i + 1, len(verts)):
        d = sum([(verts[i][k] - verts[j][k])**2 for k in range(3)])
        edges.append([i, j, d])

edges.sort(key = lambda v: v[2])

parents = [[None, 1] for v in verts]

part1_result = 0
part2_result = 0
for k, e in enumerate(edges):
    i, j, d = e

    #if k == 10:
    if k == 1000:
        clusters = []
        for p, s in parents:
            if p == None:
                clusters.append(s)

        clusters.sort(reverse=True)

        part1_result = 1
        for x in clusters[:3]:
            part1_result *= x

    pi = i
    while parents[pi][0] != None:
        pi = parents[pi][0]

    pj = j
    while parents[pj][0] != None:
        pj = parents[pj][0]

    if pi == pj:
        continue

    parents[pj][0] = pi
    parents[pi][1] += parents[pj][1]
    part2_result = verts[i][0]*verts[j][0]


print(f"Part 1: {part1_result}")
print(f"Part 2: {part2_result}")


