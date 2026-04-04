import math

x = float(input("Введите параметр x: "))
y = float(input("Введите параметр y: "))

z1 = math.cos(x) ** 4 + math.sin(y) ** 2 + (1 / 4) * (math.sin(2 * x) ** 2) - 1
print("{0:.2f} {1:.2f} {2:.4f}".format(x, y, z1))

z2 = math.sin(y + x) * math.sin(y - x)
print("{0:.2f} {1:.2f} {2:.4f}".format(x, y, z2))
