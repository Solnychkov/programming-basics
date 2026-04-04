import math
import random

n = int(input("Элементов в массиве(N<=30) N: "))
if n > 30: n = 30
elif n < 5: n = 5

print("Начальное состояние")
mas = []
for i in range(n):
    mas.append(random.uniform(-5, 5))
    print("{0: 7.3f}".format(mas[i]), end=" ")
print()

imin = 0
for i in range(1, n):
    if mas[i] < mas[imin]:
        imin = i
print("Номер минимального элемента:", imin)

first_neg = -1
second_neg = -1
for i in range(n):
    if mas[i] < 0:
        if first_neg == -1:
            first_neg = i
        elif second_neg == -1:
            second_neg = i
            break

if first_neg != -1 and second_neg != -1:
    s = 0.0
    for i in range(first_neg + 1, second_neg):
        s += mas[i]
    print("Сумма между 1-м и 2-м отрицательными: {0:.3f}".format(s))
else:
    print("Менее двух отрицательных элементов")

j = 0
for i in range(n):
    if abs(mas[i]) <= 1.0:
        mas[j], mas[i] = mas[i], mas[j]
        j += 1

print("Конечное состояние")
print()
for i in range(n):
    print("{0: 7.3f}".format(mas[i]), end=" ")
