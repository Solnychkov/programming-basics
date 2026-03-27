x = float(input("X="))
y = float(input("Y="))
R = float(input("R="))

flag = False

if x <= 0 and y >= 0 and x**2 + y**2 <= R**2:
    flag = True
elif 0 <= x <= R and y <= 0 and y >= 2 * abs(x - R / 2) - R:
    flag = True

if flag:
    print("Точка {:.4f}, {:.4f} попадает в область.".format(x, y))
else:
    print("Точка {:.4f}, {:.4f} не попадает в область.".format(x, y))
