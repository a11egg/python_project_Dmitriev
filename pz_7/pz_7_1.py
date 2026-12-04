# Вариант 12, задание 1.
# Дана непустая строка S и целое число N (> 0). Вывести строку,
# содержащую символы строки S, между которыми вставлено по N
# символов «*» (звездочка).


def insert_stars(text, n):
    return ('*' * n).join(text)


def main():
    try:
        s = input('Введи непустую строку S: ')
        if not s:
            raise ValueError('Строка должна быть непустой')
        n = int(input('Введи целое число N (> 0): '))
        if n <= 0:
            raise ValueError('N должно быть больше 0')
    except ValueError as error:
        print('Ошибка ввода:', error)
        return

    print('Исходная строка: ', s)
    print('Результирующая строка: ', insert_stars(s, n))


if __name__ == '__main__':
    main()