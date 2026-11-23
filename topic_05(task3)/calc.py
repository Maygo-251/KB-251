import functions
import operations

def main():
    actions = {
        '+': functions.add,
        '-': functions.subtract,
        '*': functions.multiply,
        '/': functions.divide
    }

    print("Калькулятор запущено.")

    while True:
        try:
            op, a, b = operations.get_user_data()
            if op is None:
                print("Роботу калькулятора завершено.")
                break

            result = actions[op](a, b)
            print(f"Результат: {result}")

        except KeyboardInterrupt:
            print("\nПрограму перервано користувачем.")
            break
        except Exception as e:
            print(f"Виникла непередбачена помилка: {e}")

if __name__ == "__main__":
    main()