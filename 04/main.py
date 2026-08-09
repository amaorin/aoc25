import sys

with open(sys.argv[1], "r") as f:
    inp = f.read()

line_len = inp.index("\n")
line_cnt = inp.count("\n")
rmap = inp.replace("\n", "")

def Part1():
    cmap = rmap

    result = 0
    for y in range(line_cnt):
        for x in range(line_len):
            if rmap[y*line_len + x] != "@":
                continue

            nearby = 0
            for dy in range(-1, 2):
                for dx in range(-1, 2):
                    if (y + dy) in range(line_cnt) and (x + dx) in range(line_len):
                        nearby += (1 if rmap[(y+dy)*line_len + (x + dx)] == "@" else 0)
            if nearby < 4 + 1:
                result += 1
                cmap = cmap[:y*line_len + x] + "x" + cmap[y*line_len + x+1:]

    for y in range(line_cnt):
        print(cmap[y*line_len:(y+1)*line_len])


    print(f"Part 1: {result}")

def Part2():
    cmap = rmap
    zmap = rmap

    result = 0

    while True:
        for y in range(line_cnt):
            for x in range(line_len):
                if zmap[y*line_len + x] != "@":
                    continue

                nearby = 0
                for dy in range(-1, 2):
                    for dx in range(-1, 2):
                        if (y + dy) in range(line_cnt) and (x + dx) in range(line_len):
                            nearby += (1 if zmap[(y+dy)*line_len + (x + dx)] == "@" else 0)
                if nearby < 4 + 1:
                    cmap = cmap[:y*line_len + x] + "x" + cmap[y*line_len + x+1:]

        removed = cmap.count("x")

        if removed == 0:
            break

        result += removed
        print(f"Removed {removed} roll{"s" if removed > 1 else ""} of paper")
        for y in range(line_cnt):
            print(cmap[y*line_len:(y+1)*line_len])
        print()

        cmap = cmap.replace("x", ".")
        zmap = cmap


    print(f"Part 2: {result}")

Part1()
Part2()
