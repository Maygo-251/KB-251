def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Помилка: ділення на нуль неможливе!"

def get_number(prompt):
    """Запитує число у користувача та обробляє помилку некоректного введення."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Помилка: введено не число. Спробуйте ще раз.")

def get_user_data():
    """Запитує операцію та два числа від користувача з обробкою виняткових ситуацій."""
    valid_operations = ('+', '-', '*', '/')
    
    while True:
        operation = input("\nВведіть операцію (+, -, *, /) або 'q' для виходу: ").strip()
        
        if operation.lower() == 'q':
            return None, None, None
            
        if operation not in valid_operations:
            print("Помилка: невідома операція. Оберіть одну з: +, -, *, /.")
            continue
            
        num1 = get_number("Введіть перше число: ")
        num2 = get_number("Введіть друге число: ")
        return operation, num1, num2

def main():
    operations = {
        '+': add,
        '-': subtract,
        '*': multiply,
        '/': divide
    }
    
    print("Калькулятор запущено.")
    
    while True:
        try:
            op, a, b = get_user_data()
            if op is None:
                print("Роботу калькулятора завершено.")
                break
                
            result = operations[op](a, b)
            print(f"Результат: {result}")
            
        except KeyboardInterrupt:
            print("\nПрограму перервано користувачем.")
            break
        except Exception as e:
            print(f"Виникла непередбачена помилка: {e}")

if __name__ == "__main__":
    main()