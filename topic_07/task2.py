class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Студент: {self.name}, Вік: {self.age}"


# Створення списку об'єктів класу Student
students = [
    Student("Олександр", 20),
    Student("Аня", 19),
    Student("Дмитро", 22),
    Student("Марія", 18),
    Student("Богдан", 21)
]

# Сортування за ім'ям (за алфавітом)
print("Сортування за ім'ям:")
for student in sorted(students, key=lambda s: s.name):
    print(student)

# Сортування за віком (за зростанням)
print("\nСортування за віком:")
for student in sorted(students, key=lambda s: s.age):
    print(student)