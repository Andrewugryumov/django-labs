groupmates = [
    {
        "name": "Михаил",
        "group": "2251",
        "age": 22,
        "marks": [4, 3, 5, 5, 4],
    },
    {
        "name": "Ольга",
        "group": "2251",
        "age": 21,
        "marks": [3, 2, 3, 4, 3],
    },
    {
        "name": "Георгий",
        "group": "2251",
        "age": 19,
        "marks": [3, 5, 4, 3, 5],
    },
    {
        "name": "Валентин",
        "group": "2251",
        "age": 18,
        "marks": [5, 5, 5, 4, 5],
    },
    {
        "name": "Леонид",
        "group": "2251",
        "age": 18,
        "marks": [3, 3, 3, 3, 5],
    },
]


def print_students(students):
    print(
        "Имя студента".ljust(15),
        "Группа".ljust(8),
        "Возраст".ljust(8),
        "Оценки".ljust(20),
    )

    for student in students:
        print(
            student["name"].ljust(15),
            student["group"].ljust(8),
            str(student["age"]).ljust(8),
            str(student["marks"]).ljust(20),
        )
    print()


def filter_students_by_average(students, avg_mark):
    result = []

    for student in students:
        total = 0
        count = 0

        for mark in student["marks"]:
            total += mark
            count += 1

        average = total / count

        if average > avg_mark:
            result.append(student)

    return result


def print_result(students):
    print("Студенты со средним баллом выше 4:")
    for student in students:
        print(student["name"])


# Вывод полной таблицы
print_students(groupmates)

# Фильтрация
avg_arr = filter_students_by_average(groupmates, 4)

# Вывод результата
print_result(avg_arr)
