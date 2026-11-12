def find_insert_position(sorted_list, new_element):
    """Шукає індекс для вставки нового елемента у відсортований список."""
    for index, value in enumerate(sorted_list):
        # Якщо поточний елемент більший або дорівнює новому,
        # це і є потрібна позиція для вставки
        if value >= new_element:
            return index
            
    # Якщо новий елемент більший за всі існуючі, 
    # його позиція - в самому кінці (дорівнює довжині списку)
    return len(sorted_list)

# Тестування функції
my_sorted_list = [10, 20, 30, 40, 50]
element_to_insert = 35

position = find_insert_position(my_sorted_list, element_to_insert)

print(f"Відсортований список: {my_sorted_list}")
print(f"Елемент для вставки: {element_to_insert}")
print(f"Позиція для вставки: {position}")

# Перевірка вставки
my_sorted_list.insert(position, element_to_insert)
print(f"Список після вставки: {my_sorted_list}")