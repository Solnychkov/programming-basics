import random
 
fi = open("lab4_in.txt", "rt")
fo = open("lab4_ou.txt", "wt")
 
line = fi.readline().strip()
n = int(line)
if n > 30: n = 30
elif n < 5: n = 5
 
mas = []
for i in range(n):
    mas.append(random.uniform(-5, 5))
 
fo.write("Элементов в массиве: {}\n".format(n))
fo.write("Начальное состояние\n")
for i in range(n):
    fo.write("{0: 7.3f} ".format(mas[i]))
fo.write("\n")
 
imin = 0
for i in range(1, n):
    if mas[i] < mas[imin]:
        imin = i
fo.write("Номер минимального элемента: {}\n"
         .format(imin))
 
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
    fo.write("Сумма между 1-м и 2-м "
             "отрицательными: {0:.3f}\n".format(s))
else:
    fo.write("Менее двух отрицательных элементов\n")
 
j = 0
for i in range(n):
    if abs(mas[i]) <= 1.0:
        mas[j], mas[i] = mas[i], mas[j]
        j += 1
 
fo.write("Конечное состояние\n")
for i in range(n):
	fo.write("{0: 7.3f} ".format(mas[i]))
fo.write("\n")
 
fi.close()
fo.close()
