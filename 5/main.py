import numpy as np


def MakeMatr(nRow, nCol, a, b):
    """Инициализация матрицы размером nRow x nCol
    псевдослучайными величинами в диапазоне [a, b)"""
    Matr = (b - a) * np.random.random(size=(nRow, nCol)) + a
    return Matr

def PrintMatr(Matr):
    """Печать матрицы"""
    (nRow, nCol) = Matr.shape
    for Row in range(nRow):
        for Col in range(nCol):
            print("{0: 7.3f}".format(Matr[Row][Col]), end=" ")
        print()
    print()

def ColCharacteristic(Matr, col):
    """Характеристика столбца - сумма модулей
    отрицательных нечетных элементов"""
    (nRow, nCol) = Matr.shape
    s = 0
    for Row in range(nRow):
        val = int(Matr[Row][col])
        if val < 0 and val % 2 != 0:
            s += abs(val)
    return s

def SortColumns(Matr):
    """Переставить столбцы по росту характеристик"""
    (nRow, nCol) = Matr.shape
    chars = []
    for col in range(nCol):
        chars.append(ColCharacteristic(Matr, col))
    indices = sorted(range(nCol), key=lambda c: chars[c])
    NewMatr = Matr[:, indices]
    return NewMatr, chars, indices

def SumNegCols(Matr):
    """Сумма элементов в столбцах, содержащих
    хотя бы один отрицательный элемент"""
    (nRow, nCol) = Matr.shape
    total = 0
    count = 0
    for Col in range(nCol):
        has_neg = False
        col_sum = 0
        for Row in range(nRow):
            col_sum += Matr[Row][Col]
            if Matr[Row][Col] < 0:
                has_neg = True
        if has_neg:
            total += col_sum
            count += 1
    return total, count

# Основная программа
nRow = int(input("Введите количество строк: "))
nCol = int(input("Введите количество столбцов: "))

MyMatr = MakeMatr(nRow, nCol, -10, 10)
print("\nИсходная матрица:")
PrintMatr(MyMatr)

SortedMatr, chars, indices = SortColumns(MyMatr)
print("Характеристики столбцов (сумма модулей отриц. нечетных):")
for i in range(nCol):
    print("  Столбец {}: {}".format(i, chars[i]))
print()
print("Матрица после перестановки столбцов:")
PrintMatr(SortedMatr)

total, count = SumNegCols(MyMatr)
print("Количество столбцов с отрицательными элементами: {}".format(count))
print("Сумма элементов в этих столбцах: {:.3f}".format(total))
