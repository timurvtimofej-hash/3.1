#1.
kolichestvo = 0

for i in range(15):
    chislo = float(input("Введите число: "))

    if chislo == int(chislo):
        kolichestvo += 1
print("Количество целых чисел:", kolichestvo)
#2.
A = int(input("Введите число A: "))
summa = 0
for i in range(1, A + 1):
    summa += i
print("Сумма:", summa)
#3.
proizvedenie = 1
for i in range(8):
    chislo = float(input("Введите число: "))

    if chislo > 0:
        proizvedenie *= chislo
print("Произведение:", proizvedenie)
#4.
for i in range(10, 21):
    print(i, "в квадрате =", i ** 2)
#5.
N = int(input("Сколько чисел вы хотите ввести? "))
summa = 0
for i in range(N):
    chislo = float(input("Введите число: "))

    if chislo < 0:
        summa += chislo
print("Сумма отрицательных чисел:", summa)
#6.
N = int(input("Сколько чисел вы хотите ввести? "))
otricatelnye = 0
polozhitelnye = 0
nuli = 0
for i in range(N):
    chislo = float(input("Введите число: "))

    if chislo < 0:
        otricatelnye += 1
    elif chislo > 0:
        polozhitelnye += 1
    else:
        nuli += 1
print("Отрицательных чисел:", otricatelnye)
print("Положительных чисел:", polozhitelnye)
print("Нулей:", nuli)
#7.
A = int(input("Введите A: "))
B = int(input("Введите B: "))
K = int(input("Введите K: "))
for i in range(A, B + 1):
    if i % K == 0:
        print(i)
#8.
for toll in range(1, 21):
    santimetry = toll * 2.5
    print(toll, "дюймов =", santimetry, "сантиметров")
#9.
S = float(input("Введите начальную сумму: "))
N = int(input("Введите количество лет: "))
for i in range(N):
    S = S * 1.03
print("Сумма через", N, "лет:", round(S, 2), "евро")
#10.
for i in range(10):
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))

    if a > b:
        print("Большее число:", a)
    elif b > a:
        print("Большее число:", b)
    else:
        print("Числа равны")
#11.
import random
K = random.randint(1, 9)
print("Случайное число:", K)
proizvedenie = 1
kolichestvo = 0
for i in range(10, 100):
    if i % 2 != 0 and i % K == 0:
        proizvedenie *= i
        kolichestvo += 1
if kolichestvo > 0:
    print("Произведение:", proizvedenie)
else:
    print("Подходящих чисел нет")
#12.
N = int(input("Введите количество косилок: "))
m = float(input("Введите время работы первой косилки в часах: "))
summa = 0
for i in range(N):
    chasy = m + i * (10 / 60)
    summa += chasy
print("Общее время работы:", round(summa, 2), "часов")
#13.
kolichestvo = 0
summa = 0
for i in range(100, 1001):
    if i % 7 == 0:
        print(i)
        kolichestvo += 1
        summa += i
print("Количество чисел:", kolichestvo)
print("Сумма чисел:", summa)