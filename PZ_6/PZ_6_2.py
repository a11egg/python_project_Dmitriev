# Вариант 12. Задание 2.
# Дан список размера N. Найти два соседних элемента, сумма которых
# максимальна, и вывести эти элементы в порядке возрастания их индексов.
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


n = input_int("Введи размер списка N (не меньше 2): ")
while n < 2:
    print("N должно быть не меньше 2!")
    n = input_int("Введи размер списка N (не меньше 2): ")

a = []
for i in range(n):
    a.append(random.randint(-100, 100))

print("Исходный список:", a)

best = 0
for i in range(1, n - 1):
    if a[i] + a[i + 1] > a[best] + a[best + 1]:
        best = i

print("Соседние элементы с максимальной суммой:", a[best], a[best + 1])
print("Их сумма:", a[best] + a[best + 1])