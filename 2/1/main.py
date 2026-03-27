import math

x = float(input("Введите значение x: "))
y = 0

if x <= -10: y = -2
elif x <= -6: y = math.sqrt(4 - (x + 8)**2) - 2
elif x <= 2: y = x/2 + 1
elif x <= 6: y = 0
elif x > 6: y = (x-6)**2

print("X={0:.2f} Y={1:.2f}".format(x,y))
