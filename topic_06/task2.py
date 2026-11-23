students = [
    {"name": "Артем", "grade": 85},
    {"name": "Ганна", "grade": 92},
    {"name": "Дмитро", "grade": 78},
    {"name": "Настя", "grade": 55},
    {"name": "Богдан", "grade": 70}
]

# Сортування за ім'ям (в алфавітному порядку)
sorted_by_name = sorted(students, key=lambda student: student["name"])

# Сортування за оцінкою (за зростанням)
sorted_by_grade = sorted(students, key=lambda student: student["grade"])

# Сортування за оцінкою (за спаданням — від найвищої до найнижчої)
sorted_by_grade_desc = sorted(students, key=lambda student: student["grade"], reverse=True)

print("Сортування за ім'ям:")
for s in sorted_by_name:
    print(f"  {s['name']}: {s['grade']}")

print("\nСортування за оцінкою (за зростанням):")
for s in sorted_by_grade:
    print(f"  {s['name']}: {s['grade']}")

print("\nСортування за оцінкою (за спаданням):")
for s in sorted_by_grade_desc:
    print(f"  {s['name']}: {s['grade']}")