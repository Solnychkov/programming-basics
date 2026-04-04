import math


def f1(a, x):
    y = math.cos(x) ** 4 + math.sin(a) ** 2 + (1 / 4) * math.sin(2 * x) ** 2 - 1
    return y


def f2(a, x):
    y = math.sin(a + x) * math.sin(a - x)
    return y


fi = open("lab1_in.txt", "rt")
fo = open("lab1_ou.txt", "wt")
line = fi.readline()
line = fi.readline()

fo.write("+========+=======+=========+=========+\n")
fo.write("I   X    I   Y   I   Z1    I   Z2    I\n")
fo.write("+========+=======+=========+=========+\n")
for line in fi:
    if line == "\n":
        continue
    (b, c) = line.split()
    x = float(b)
    y = float(c)

    fo.write("I {0: .2f} I {1: .2f} I {2: 6.4f} I".format(x, y, f1(y, x)))
    fo.write("{0: 6.4f} I\n".format(f2(y, x)))
    fo.write("+--------+-------+---------+---------+\n")

fi.close()
fo.close()
