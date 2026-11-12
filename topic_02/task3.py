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

def calculator_match(num1, num2, operation):
    match operation:
        case '+':
            return add(num1, num2)
        case '-':
            return subtract(num1, num2)
        case '*':
            return multiply(num1, num2)
        case '/':
            return divide(num1, num2)
        case _:
            return "Помилка: невідома операція!"


try:
    number1 = float(input("Введіть перше число: "))
    
    operator = input("Введіть операцію (+, -, *, /): ")
    
    number2 = float(input("Введіть друге число: "))
    
    result = calculator_match(number1, number2, operator)
    print(f"Результат: {result}")

except ValueError:
    print("Помилка: ви ввели не число! Спробуйте ще раз.")