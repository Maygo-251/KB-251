def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Помилка: ділення на нуль!"
    return x / y

def calculator(num1, num2, operation):
    if operation == '+':
        return add(num1, num2)
    elif operation == '-':
        return subtract(num1, num2)
    elif operation == '*':
        return multiply(num1, num2)
    elif operation == '/':
        return divide(num1, num2)
    else:
        return "Помилка: невідома операція!"

print("Зациклений калькулятор")

while True:
    print("\nНове обчислення")
    
    try:
        user_input = input("Введіть перше число (або 'q' для виходу): ")
        
        if user_input.lower() in ['q', 'й', 'exit', 'вихід']:
            print("Роботу калькулятора завершено.")
            break 
            
        number1 = float(user_input)
        
        operator = input("Введіть операцію (+, -, *, /): ")
        
        number2 = float(input("Введіть друге число: "))
        
        result = calculator(number1, number2, operator)
        print(f"Результат: {result}")

    except ValueError:
       
        print("Помилка: ви ввели не число! Спробуйте ще раз.")