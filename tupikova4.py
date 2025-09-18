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
    print(i, end=' ')