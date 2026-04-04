import math

print("Введите Xbeg, Xend, Dx и Eps")
xb = float(input("Xbeg="))
xe = float(input("Xend="))
dx = float(input("Dx="))
eps = float(input("Eps="))

print("+--------+--------+-----+")
print("I   X    I   Y    I   N I")
print("+--------+--------+-----+")

xt = xb
while xt <= xe:
    an = -1/xt
    n = 0
    y = math.pi/2 + an

    while True:
        k = -(2*n+1)/((2*n+3)*xt**2)
        an *= k
        y += an
        n += 1

        if abs(an) < eps:
            break
    print("I{0: 7.2f} I{1: 7.3f} I{2: 4} I".format(xt, y, n))
    xt += dx

print("+--------+--------+-----+")
