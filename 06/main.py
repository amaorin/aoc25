import sys

with open(sys.argv[1], "r") as f:
    inp = f.read()

def Part1():
    syms = inp.split()

    width  = syms.count("*") + syms.count("+")
    height = len(syms) // width


    result = 0
    for x in range(width):
        op = syms[(height-1)*width + x]

        operands = [int(syms[y*width + x]) for y in range(height-1)]

        val = operands[0]
        for e in operands[1:]:
            val = (val * e if op == "*" else val + e)

        result += val

    print(f"Part 1: {result}")

def Part2():
    result = 0

    lines = inp.split("\n")[:-1]

    op_line = lines.pop(-1)

    while len(op_line) > 0:
        op = op_line[0]
        op_line = op_line[1:]
        assert op == '+' or op == '*'

        w = 0
        while op_line[w:w+1].isspace():
            w += 1

        if w >= len(op_line):
            w += 1

        op_line = op_line[w:]

        operands = []
        for i in range(w):
            operand = []
            for line in lines:
                operand.append(line[i])
            operands.append("".join(operand))

        for i in range(len(lines)):
            lines[i] = lines[i][w+1:]

        result += eval(op.join(operands))

    print(f"Part 2: {result}")

Part1()
Part2()
