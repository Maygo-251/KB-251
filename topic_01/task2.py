test_string = "  Тестовий рядок :)  "

print(f"Оригінал: '{test_string}'")

# strip() - видаляє пробіли на початку та в кінці рядка
print(f"strip(): '{test_string.strip()}'")

# capitalize() - робить першу літеру великою, а всі інші - малими
print(f"capitalize(): '{test_string.capitalize()}'")

# title() - робить першу літеру кожного слова великою
print(f"title(): '{test_string.title()}'")

# upper() - робить усі літери Великими (Caps lock)
print(f"upper(): '{test_string.upper()}'")

# lower() - робить усі літери маленькими
print(f"lower(): '{test_string.lower()}'")