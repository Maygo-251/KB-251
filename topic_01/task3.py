def discriminant(a, b, c):
    """Функція для знаходження дискримінанту"""
    discriminant = (b ** 2) - (4 * a * c)
    return discriminant

a = 2
b = 5
c = -3

d = discriminant(a, b, c)
print(f"Для рівняння {a}x² + {b}x + {c} = 0")
print(f"Дискримінант D = {d}")