# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


# Подсчет количества цифр в заданном числе
number = 12345  # Замените на нужное число
count = len(str(abs(number)))
print(f"Количество цифр в числе {number}: {count}")

# Вывод всех четных чисел от 1 до 100
print("Четные числа от 1 до 100:")
for i in range(2, 101, 2):
    print(i, '\n')


name = input("Введите ФИО: ")
country = input ("Введите страну, которую хотели бы посетить: ")
meal = input ("Введите любимое блюдо: ")
phone_color = input("Введите цвет телефона: ")
book_name = input("Введите название любимой книги: ")

with open('text.txt', 'w', encoding='utf-8') as f:
    f.write(name + '\n')
    f.write(country + '\n')
    f.write(meal + '\n')
    f.write(phone_color + '\n')
    f.write(book_name + '\n')

with open('text.txt', 'r', encoding='utf-8') as f:
    content = f.read()
    print(content)