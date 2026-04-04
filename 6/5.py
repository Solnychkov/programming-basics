import numpy as np
 
def MakeMatr(nRow, nCol, a, b):
    """Инициализация матрицы размером nRow x nCol
    псевдослучайными величинами в диапазоне [a, b)"""
    Matr = (b - a) * np.random.random(
        size=(nRow, nCol)) + a
    return Matr
 
def PrintMatr(Matr, fo):
    """Печать матрицы в файл"""
    (nRow, nCol) = Matr.shape
    for Row in range(nRow):
        for Col in range(nCol):
            fo.write("{0: 7.3f} ".format(
                Matr[Row][Col]))
        fo.write("\n")
    fo.write("\n")
 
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
    indices = sorted(range(nCol),
                     key=lambda c: chars[c])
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
 
fi = open("lab5_in.txt", "rt")
fo = open("lab5_ou.txt", "wt")
 
line = fi.readline().strip()
parts = line.split()
nRow = int(parts[0])
nCol = int(parts[1])
fi.close()
 
MyMatr = MakeMatr(nRow, nCol, -10, 10)
fo.write("Исходная матрица:\n")
PrintMatr(MyMatr, fo)
 
SortedMatr, chars, indices = SortColumns(MyMatr)
 
fo.write("Характеристики столбцов "
         "(сумма модулей отриц. нечетных):\n")
for i in range(nCol):
    fo.write("  Столбец {}: {}\n".format(
        i, chars[i]))
fo.write("\n")
 
fo.write("Матрица после перестановки столбцов:\n")
PrintMatr(SortedMatr, fo)
 
total, count = SumNegCols(MyMatr)
fo.write("Количество столбцов с отрицательными "
         "элементами: {}\n".format(count))
fo.write("Сумма элементов в этих столбцах: "
         "{:.3f}\n".format(total))
 
fo.close()
