# Вариант 12, задание 2.
# Дана строка-предложение на русском языке. Вывести самое короткое
# слово в предложении. Если таких слов несколько, то вывести последнее
# из них. Словом считать набор символов, не содержащий пробелов,
# знаков препинания и ограниченный пробелами, знаками препинания
# или началом/концом строки.
import re


def shortest_word(sentence):
    words = re.findall(r'\w+', sentence)
    if not words:
        return None
    result = words[0]
    for word in words:
        if len(word) <= len(result):
            result = word
    return result


def main():
    sentence = input('Введи предложение: ')
    print('Исходная строка: ', sentence)
    word = shortest_word(sentence)
    if word is None:
        print('В строке нет слов')
    else:
        print('Самое короткое слово: ', word)


if __name__ == '__main__':
    main()