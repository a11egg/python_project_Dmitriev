# Вариант 12. Задание 1.
# Составить функцию, которая выполнит суммирования числового ряда.


def sum_series(n, m):
    total = 0
    for i in range(n, m + 1):
        total += i
    return total


def input_int(prompt):
    value = input(prompt)
    while type(value) != int:
        try:
            value = int(value)
        except ValueError:
            print("Неправильно ввели!")
            value = input(prompt)
    return value


n = input_int("Введи начало ряда n: ")
m = input_int("Введи конец ряда m: ")

if n > m:
    print("n не должно быть больше m!")
else:
    print("Сумма ряда от", n, "до", m, "равна", sum_series(n, m))