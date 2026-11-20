# Вариант 12. Задание 2.
# Описать функцию SortDec3(A, B, C), меняющую содержимое переменных A, B, C
# таким образом, чтобы их значения оказались упорядоченными по убыванию
# (A, B, C — вещественные параметры, являющиеся одновременно входными и
# выходными). С помощью этой функции упорядочить по убыванию два данных
# набора из трех чисел: (A1, B1, C1) и (A2, B2, C2).


def sort_dec3(a, b, c):
    if a < b:
        a, b = b, a
    if a < c:
        a, c = c, a
    if b < c:
        b, c = c, b
    return a, b, c


def input_float(prompt):
    value = input(prompt)
    while type(value) != float:
        try:
            value = float(value.replace(",", "."))
        except ValueError:
            print("Неправильно ввели!")
            value = input(prompt)
    return value


def read_set(number):
    print("Набор", number)
    a = input_float("Введи A: ")
    b = input_float("Введи B: ")
    c = input_float("Введи C: ")
    return a, b, c


for set_number in (1, 2):
    a, b, c = read_set(set_number)
    a, b, c = sort_dec3(a, b, c)
    print("По убыванию:", a, b, c)