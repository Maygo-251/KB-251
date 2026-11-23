class InputHandler:
    def __init__(self, valid_operations=('+', '-', '*', '/')):
        self.valid_operations = valid_operations

    def get_number(self, prompt):
        """Запитує число у користувача та обробляє помилку введення."""
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Помилка: введено не число. Спробуйте ще раз.")

    def get_operation(self):
        """Запитує тип операції або команду виходу."""
        ops_str = ", ".join(self.valid_operations)
        while True:
            operation = input(f"\nВведіть операцію ({ops_str}) або 'q' для виходу: ").strip()
            if operation.lower() == 'q':
                return None
            if operation in self.valid_operations:
                return operation
            print(f"Помилка: невідома операція. Оберіть одну з: {ops_str}.")

    def get_user_data(self):
        """Повертає кортеж (операція, перше_число, друге_число)."""
        operation = self.get_operation()
        if operation is None:
            return None, None, None

        num1 = self.get_number("Введіть перше число: ")
        num2 = self.get_number("Введіть друге число: ")
        return operation, num1, num2