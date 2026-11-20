# Вариант 12. Задание 1.
# Дан список A размера N (N — нечетное число). Вывести его элементы с
# нечетными номерами в порядке убывания номеров: AN, AN-2, AN-4, ..., A1.
# Условный оператор не использовать.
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


n = input_int("Введи нечетный размер списка N: ")
while n < 1 or n % 2 == 0:
    print("N должно быть положительным и нечетным!")
    n = input_int("Введи нечетный размер списка N: ")

a = []
for i in range(n):
    a.append(random.randint(-100, 100))

print("Исходный список:", a)
print("Элементы с нечетными номерами в порядке убывания:", a[::-2])