# Початковий словник
my_dict = {'a': 1, 'b': 2, 'c': 3}
print(f"Початковий словник: {my_dict}")

# update() - оновлення словника (додавання нових або зміна існуючих пар)
my_dict.update({'d': 4, 'a': 10})
print(f"Після update(): {my_dict}")

# keys() - отримання всіх ключів
print(f"Ключі (keys): {list(my_dict.keys())}")

# values() - отримання всіх значень
print(f"Значення (values): {list(my_dict.values())}")

# items() - отримання пар (ключ, значення)
print(f"Пари (items): {list(my_dict.items())}")

# del() - видалення елемента за ключем (використовується оператор del)
del my_dict['b']
print(f"Після del my_dict['b']: {my_dict}")

# clear() - очищення словника
my_dict.clear()
print(f"Після clear(): {my_dict}")
