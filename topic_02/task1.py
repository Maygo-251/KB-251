import math

# Функція з попередньої теми
def get_discriminant(a, b, c):
    return (b ** 2) - (4 * a * c)

# Функція пошуку коренів
def solve_quadratic(a, b, c):
    if a == 0:
        return "Помилка: це не квадратне рівняння (a = 0)."
    
    d = get_discriminant(a, b, c)
    
    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2 * a)
        x2 = (-b - math.sqrt(d)) / (2 * a)
        return f"Рівняння має два корені: x1 = {x1}, x2 = {x2}"
    elif d == 0:
        x = -b / (2 * a)
        return f"Рівняння має один корінь: x = {x}"
    else:
        return "Рівняння не має дійсних коренів (D < 0)."

print(solve_quadratic(2, 5, -3))  
