# # Easy
# #
# # Задание 1. Работа со списками
# # Дан список:
# # numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
# # Напишите программу, которая:
# # Удаляет дубликаты из списка.
# # Сортирует список по возрастанию.
# # Добавляет 3 числа в конец списка.
# # Вставляет число 0 на позицию с индексом 2.
# # Выводит итоговый список и его длину.
# #  Пример вывода:
# # [0, 1, 2, 3, 4, 5, 6, 9, 10, 15, 16]
# # Длина списка: 11
#
# numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
# unique_numbers = list(set(numbers)) # Удаляем дубликаты
# sorted_numbers = sorted(unique_numbers) # Сортируем список
# sorted_numbers.extend([10, 15, 16]) # Добавляем три числа в конец списка
# sorted_numbers.insert(2, 0) # Вставляем число 0 на позицию с индексом 2
#
# print(sorted_numbers)
# print("Длина списка:", len(sorted_numbers))
# # Вывод:
# #[1, 2, 0, 3, 4, 5, 6, 9, 10, 15, 16]
# #Длина списка: 11


# # Задание 2. Строки и кортежи
# # Дана строка:
# # text = "Python is great!"
# # Напишите программу, которая:
# # Разделяет строку на слова.
# # Сохраняет результат в кортеж.
# # Заменяет слово "great" на "awesome" в исходной строке.
# # Выводит новую строку и последний элемент кортежа.
# #  Пример вывода:
# # Python is awesome!
# # 'great!'
#
# text = "Python is great!"
# words_list = text.split() # Разделение строки на слова
# words_tuple = tuple(words_list) # Преобразование списка в кортеж
# new_text = text.replace("great!", "awesome!") # Замена слово "great" на "awesome"
#
# print(new_text)
# print(repr(words_tuple[-1])) # вывод последнего элемента в кавычках
# # Вывод:
# # Python is awesome!
# # 'great!'


# # Задание 3. Работа с файлами
# # Напишите программу, которая:
# # Создаёт файл hello.txt и записывает в него строку:
# # Hello, World!
# # Читает файл и выводит его содержимое.
# # Добавляет в конец файла строку:
# # This is a text file.
# # Снова читает и выводит содержимое файла.
# # Пример вывода:
# # Hello, World!
# # Hello, World!
# # This is a text file.
#
# with open('hello.txt', 'w') as file: # Создание файла и запись первой строки
#     file.write('Hello, World!\n')
#
# with open('hello.txt', 'r') as file: # Читаем файл и выводим содержимое
#     content = file.read()
#     print(content.strip()) # strip() Уберет лишние символы переноса строки
#
# with open('hello.txt', 'a') as file: # добавляем вторую строку в конец файла
#     file.write('This is a text file.\n')
#
# with open('hello.txt', 'r') as file: # Снова читаем и выводим содержимое файла
#     updated_content = file.read()
#     print( updated_content.strip())
# # Вывод:
# # Hello, World!
# # Hello, World!
# # This is a text file.


# # Middle
# #
# # Задание 1. Словари и множества
# # Дан словарь:
# # student = {"name": "Alice", "age": 20, "city": "Moscow"}
# # Напишите программу, которая:
# # Добавляет ключ "grades" со значением [5, 4, 3, 5, 4].
# # Удаляет ключ "age".
# # Преобразует список оценок в множество.
# # Выводит все ключи словаря и множество оценок.
# #  Пример вывода:
# # dict_keys(['name', 'city', 'grades'])
# # {3, 4, 5}
# student = {"name": "Alice", "age": 20, "city": "Moscow"} # Исходный словарь
#
# student["grades"] = [5, 4, 3, 5, 4] # добавляем ключ grades
#
# del student["age"] # удаляем ключ age
#
# grade_set = set(student["grades"]) # Преобразует список оценок в множество
#
# print(student.keys())
# print(grade_set)
# # Вывод:
# # dict_keys(['name', 'city', 'grades'])
# # {3, 4, 5}


# # Задание 2. Обработка исключений
# #
# # Напишите функцию divide(a, b), которая:
# # Возвращает результат деления a / b.
# # При делении на ноль выводит сообщение:
# # Ошибка: деление на ноль!
# # Проверьте функцию для случаев:
# # divide(10, 2) → должно вернуть 5.0
# # divide(5, 0) → должно вывести сообщение об ошибке
# #  Пример вывода:
# # 5.0
# # Ошибка: деление на ноль!
# def divide(a, b):
#     try:
#         result = a/b # пробуем выполнить операцию деления
#         return result
#     except ZeroDivisionError:
#         print("Ошибка: деление на ноль!") # если возникает ошибка деления на ноль, печатаем сообщение
# print(divide(10, 2))
# print(divide(5, 0)) # должно вывести сообщение: "Ошибка: деление на ноль!"
# # Вывод
# # 5.0
# # Ошибка: деление на ноль!
# # None


# # Задание 3. Чтение и запись файлов
# # Дан список чисел:
# # numbers = [12, 45, 78, 34, 56]
# # Напишите программу, которая:
# # Записывает список в файл data.txt, каждое число — с новой строки.
# # Читает файл и вычисляет сумму чисел.
# # Записывает результат в файл sum.txt в формате:
# # Сумма чисел: 225
# # Пример вывода (в файле sum.txt):
# # Сумма чисел: 225
# # numbers = [12, 45, 78, 34, 56]
# #
# with open('data.txt', 'w') as file: # запись списка в файл data.txt
#     for num in numbers:
#         file.write(str(num) + '\n')
#
# total_sum = 0 # чтение данных из файла и подсчет суммы
# with open('data.txt', 'r') as file:
#     lines = file.readlines()
#     for line in lines:
#         total_sum += int(line.strip())
#
# with open('sum.txt', 'w') as file: # запись результата в файл sum.txt
#     file.write(f"Сумма чисел:{total_sum}\n")
#
# print(f"Сумма чисел:{total_sum}")
# # Вывод:
# # Сумма чисел:225


# # Hard
# #
# # Задание 1. JSON и словари
# # Дан словарь:
# # book = {"title": "Python", "price": 500, "year": 2023}
# # Напишите программу, которая:
# # Записывает словарь в файл book.json.
# # Читает файл и увеличивает цену (price) на 10%.
# # Сохраняет обновлённый словарь в файл book_updated.json.
# # Пример содержимого book_updated.json:
# # {"title": "Python", "price": 550, "year": 2023}
# import json
#
# book = {"title": "Python", "price": 500, "year": 2023}
#
# with open('book.json', 'w') as file: # сохраняем словарь в файл book.json.
#     json.dump(book, file)
#
# with open('book.json', 'r') as file: # Читаем файл и увеличиваем цену (price) на 10%.
#     loaded_book = json.load(file)
#     loaded_book['price'] *= 1.1
#
# with open('book_updated.json', 'w') as file: # Сохраняем обновлённый словарь в файл book_updated.json.
#     json.dump(loaded_book, file, indent=4)
# # Вывод:
# # book.json:{"title": "Python", "price": 500, "year": 2023}
# # book_updated.json:{
# #     "title": "Python",
# #     "price": 550.0,
# #     "year": 2023
# # }


# # Задание 2. Обработка ошибок при работе с файлами
# # Напишите функцию read_file(filename), которая:
# # Читает содержимое файла.
# # Обрабатывает ошибки:
# # Если файл не существует →, выводит "Файл не найден!"
# # Если нет доступа → выводит "Ошибка доступа!" Проверьте функцию:
# # С несуществующим файлом (unknown.txt)
# # С существующим файлом (book.json)
# # Пример вывода:
# # Файл не найден!
# # {'title': 'Python', 'price': 500, 'year': 2023}
# import json
#
# def read_file(filename):
#     try:
#         with open(filename, 'r') as file: # если файл содержит json-данные, пытаемся декодировать
#             content = file.read()
#             try:
#                 parsed_data = json.loads(content)
#                 return parsed_data # если файл не содержит валидный json, возвращаем обычный контент
#             except json.JSONDecodeError:
#                 return content
#     except FileNotFoundError:
#         print("Файл не найден!")
#     except PermissionError:
#         print("Ошибка доступа!")
#
# result_1 = read_file("unknown.txt")
# result_2 = read_file("book.json")
# if result_1 is not None:
#     print(result_1)
# if result_2 is not None:
#     print(result_2)
# # Вывод:
# # Файл не найден!
# # {'title': 'Python', 'price': 500, 'year': 2023}


# Задание 3. Мини-проект: Список задач
# В файле tasks.txt записаны задачи:
# Купить молоко.
# Сделать уроки.
# Позвонить другу.
# Напишите программу, которая:
# Читает задачи из файла.
# Позволяет добавлять новые задачи (ввод с клавиатуры).
# При вводе exit сохраняет все задачи обратно в файл.
# Пример работы:
# Текущие задачи:
# 1. Купить молоко
# 2. Сделать уроки
# 3. Позвонить другу.
# Введите новую задачу (или 'exit'): Записаться на курс.
# Введите новую задачу (или 'exit'): exit
# Файл обновлён!
def load_tasks():
    """Функция для загрузки текущих задач из файла"""
    try:
        with open('tasks.txt', mode='r', encoding='utf-8') as file:
            tasks = file.read().splitlines()
    except FileNotFoundError:
        tasks = []
    return tasks


def save_tasks(tasks):
    """Функция для сохранения задач в файл"""
    try:
        with open('tasks.txt', mode='w', encoding='utf-8') as file:
            file.write("\n".join(tasks))
        return True
    except Exception as e:
        print(f"Ошибка при сохранении: {e}")
        return False


def main():
    tasks = load_tasks() # Загружаем текущие задачи

    print("Текущие задачи:") # Показываем текущий список задач
    if tasks:
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")
    else:
        print("(список пуст)")

    print("\n" + "=" * 40)

    while True: # Цикл для добавления новых задач
        new_task = input("\nВведите новую задачу (или 'exit' для выхода): ").strip()

        if new_task.lower() == 'exit':
            break

        if not new_task:
            print("Задача не может быть пустой!")
            continue

        tasks.append(new_task)
        if save_tasks(tasks): # немедленное сохранение изменений после добавления задачи
            print(f"✅ Задача '{new_task}' добавлена!")
        else:
            print("❌ Ошибка при добавлении задачи!")
            break

    print("\nФайл обновлен!")

# Запуск основной программы
main()
# Вывод:
# Текущие задачи:
# 1. Купить молоко.
# 2. Сделать уроки.
# 3. Позвонить другу.
# 4. Записаться на курс.




