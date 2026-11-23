import logging
import functions
import operations

# Налаштування логування у файл calc.log
logging.basicConfig(
    filename="calc.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

def main():
    actions = {
        '+': functions.add,
        '-': functions.subtract,
        '*': functions.multiply,
        '/': functions.divide
    }

    print("Калькулятор запущено.")
    logging.info("Програму калькулятор запущено.")

    while True:
        try:
            op, a, b = operations.get_user_data()
            if op is None:
                print("Роботу калькулятора завершено.")
                logging.info("Користувач завершив роботу програми.")
                break

            result = actions[op](a, b)
            print(f"Результат: {result}")

            # Запис введених даних, операції та результату в лог
            if isinstance(result, str) and result.startswith("Помилка"):
                logging.warning(f"Введені дані: a={a}, b={b} | Операція: '{op}' | Результат: {result}")
            else:
                logging.info(f"Введені дані: a={a}, b={b} | Операція: '{op}' | Результат: {result}")

        except KeyboardInterrupt:
            print("\nПрограму перервано користувачем.")
            logging.warning("Програму примусово перервано (KeyboardInterrupt).")
            break
        except Exception as e:
            print(f"Виникла непередбачена помилка: {e}")
            logging.error(f"Непередбачена помилка: {e}")

if __name__ == "__main__":
    main()