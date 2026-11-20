# Вариант 12. Задание 3.
# Дан список размера N и целое число K (1 < K < N). Осуществить сдвиг
# элементов списка вправо на K позиций (при этом A1 перейдет в AK+1,
# A2 — в AK+2, ..., AN-K — в AN, а исходное значение K последних элементов
# будет потеряно). Первые K элементов полученного списка положить равными 0.
import random


def input_int(prompt):
    value = input(prompt)
    while type(value) != int:
        try:
            value = int(value)
        except ValueError:
            print("Неправильно ввели!")
            value = input(prompt)
    return value


n = input_int("Введи размер списка N (не меньше 3): ")
while n < 3:
    print("N должно быть не меньше 3!")
    n = input_int("Введи размер списка N (не меньше 3): ")

k = input_int("Введи K (1 < K < N): ")
while k <= 1 or k >= n:
    print("K должно быть больше 1 и меньше N!")
    k = input_int("Введи K (1 < K < N): ")

a = []
for i in range(n):
    a.append(random.randint(-100, 100))

print("Исходный список:", a)

a = [0] * k + a[:n - k]

print("Список после сдвига вправо на", k, "позиций:", a)