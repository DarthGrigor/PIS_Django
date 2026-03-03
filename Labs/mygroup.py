groupmates = [
    {
        "Имя": "Рубен",
        "Фамилия": "Акобян",
        "Экзамены": ["Информатика", "ЭЭиС", "Web"],
        "Оценки": [5, 5, 5]
    },
    {
        "Имя": "Роман",
        "Фамилия": "Амиров",
        "Экзамены": ["АиС", "1С", "Инф.без"],
        "Оценки": [3, 5, 5]
    },
    {
        "Имя": "Иван",
        "Фамилия": "Байгушев",
        "Экзамены": ["ППСУБДиЗ", "Сет.Технологии", "КТП"],
        "Оценки": [5, 4, 5]
    },
    {
        "Имя": "Ирина",
        "Фамилия": "Баринштейн",
        "Экзамены": ["Философия", "Анг.Язык", "КТП"],
        "Оценки": [4, 3, 5]
    },
    {
        "Имя": "Сабзали",
        "Фамилия": "Бахталиев",
        "Экзамены": ["Информатика", "ФКиС", "КТП"],
        "Оценки": [5, 4, 3]
    },
    ]

# Вспомогательная функция для расчёта среднего балла
def calculate_average(Оценки):
    return sum(Оценки) / len(Оценки)

# Функция фильтрации студентов по среднему баллу
def filter_students_by_average(students, average_threshold):
    filtered_students = []
    for student in students:
        avg_mark = calculate_average(student['Оценки'])
        if avg_mark > average_threshold:
            filtered_students.append(student)
    return filtered_students

# Запрашиваем у пользователя минимальный средний балл
threshold = float(input("Введите минимально допустимый средний балл: "))

# Отфильтрованный список студентов
filtered_groupmates = filter_students_by_average(groupmates, threshold)

# Печать результатов
if not filtered_groupmates:
    print("Нет студентов с таким средним баллом.")
else:
    def print_students(students):
        print(u"Имя".ljust(15), u"Фамилия".ljust(10), u"Экзамены".ljust(30), u"Оценки".ljust(20))
        for student in students:
            print(student["Имя"].ljust(15), student["Фамилия"].ljust(10),
                  str(student["Экзамены"]).ljust(30), str(student["Оценки"]).ljust(20))

    print_students(filtered_groupmates)
