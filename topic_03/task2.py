my_list = [3, 1, 4]
print(f"Початковий список: {my_list}")

# append() - додавання одного елемента в кінець
my_list.append(5)
print(f"Після append(5): {my_list}")

# extend() - розширення списку іншим списком
my_list.extend([9, 2])
print(f"Після extend([9, 2]): {my_list}")

# insert(id, val) - вставка елемента за індексом
my_list.insert(1, 8)
print(f"Після insert(1, 8): {my_list}")

# copy() - створення копії списку
copied_list = my_list.copy()
print(f"Копія списку (copy): {copied_list}")

# sort() - сортування елементів
my_list.sort()
print(f"Після sort(): {my_list}")

# reverse() - зміна порядку на зворотний
my_list.reverse()
print(f"Після reverse(): {my_list}")

# remove(val) - видалення першого входження елемента
my_list.remove(4)
print(f"Після remove(4): {my_list}")

# clear() - очищення списку
my_list.clear()
print(f"Після clear(): {my_list}")