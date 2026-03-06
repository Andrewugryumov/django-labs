from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'index.html', {})

def static_page(request):
    return render(request, 'static_handler.html', {})
from django.shortcuts import render

# Данные о студентах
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

def home(request):
    # Вычисляем средний балл для каждого студента
    for student in groupmates:
        marks = student['marks']
        student['average'] = sum(marks) / len(marks) if marks else 0

    # Передаём список в шаблон
    return render(request, 'index.html', {'students': groupmates})
