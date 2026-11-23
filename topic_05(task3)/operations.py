def get_number(prompt):
    """Запитує число у користувача та обробляє помилку некоректного введення."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Помилка: введено не число. Спробуйте ще раз.")

def get_operation():
    """Запитує тип операції або команду виходу."""
    valid_operations = ('+', '-', '*', '/')
    
    while True:
        operation = input("\nВведіть операцію (+, -, *, /) або 'q' для виходу: ").strip()
        if operation.lower() == 'q':
            return None
        if operation in valid_operations:
            return operation
        print("Помилка: невідома операція. Оберіть одну з: +, -, *, /.")

def get_user_data():
    """Збирає операцію та два числа для обчислення."""
    operation = get_operation()
    if operation is None:
        return None, None, None
        
    num1 = get_number("Введіть перше число: ")
    num2 = get_number("Введіть друге число: ")
    return operation, num1, num2