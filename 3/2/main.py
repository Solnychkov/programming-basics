import math
import random

R = float(input("R="))

print("+-------+--------+-------+")
print("I   X   I    Y   I  Res  I")
print("+-------+--------+-------+")

for n in range(10):
    x = random.uniform(-1, 4)
    y = random.uniform(-1, 10)
    flag = False

    if x <= 0 and y >= 0 and x**2 + y**2 <= R**2:
        flag = True
    elif 0 <= x <= R and y <=0 and y >= 2 * abs(x - R/2) - R:
        flag = True

    print("I{0: 7.2f}I {1: 7.2f}I".format(x, y), end=" ")
    print(" {0:3}  I".format("Yes" if flag else "No"))
    
print("+-------+--------+-------+")
