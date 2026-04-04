import math

print("Введите Xbeg, Xend и Dx")
xb = float(input("Xbeg="))
xe = float(input("Xend="))
dx = float(input("Dx="))
print("Xbeg={0: 7.2f} Xend = {1: 7.2f}".format(xb, xe))
print("  Dx={0: 7.2f}".format(dx))

xt = xb

print("+---------+--------+")
print("I   X     I    Y   I")
print("+---------+--------+")


while xt <= xe:
    if xt <= -10:
        y = -2
    elif xt <= -6:
        y = math.sqrt(4 - (xt + 8) ** 2) - 2
    elif xt <= 2:
        y = xt / 2 + 1
    elif xt <= 6:
        y = 0
    elif xt > 6:
        y = (xt - 6) ** 2

    print("I{0: 7.2f}  I{1: 7.2f} I".format(xt, y))
    xt += dx

print("+---------+--------+")
