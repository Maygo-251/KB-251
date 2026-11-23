import logging
from functions import MathOperations
from operations import InputHandler


class Calculator:
    def __init__(self, log_file="calc.log"):
        self.math = MathOperations()
        self.actions = {
            '+': self.math.add,
            '-': self.math.subtract,
            '*': self.math.multiply,
            '/': self.math.divide
        }
        self.input_handler = InputHandler(tuple(self.actions.keys()))
        self._setup_logging(log_file)

    def _setup_logging(self, log_file):
        """Налаштовує запис логів у файл."""
        logging.basicConfig(
            filename=log_file,
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s",
            encoding="utf-8"
        )

    def calculate(self, op, a, b):
        """Виконує обрану операцію та логує результат."""
        result = self.actions[op](a, b)
        if isinstance(result, str) and result.startswith("Помилка"):
            logging.warning(f"Дані: a={a}, b={b} | Операція: '{op}' | Результат: {result}")
        else:
            logging.info(f"Дані: a={a}, b={b} | Операція: '{op}' | Результат: {result}")
        return result
    def run(self):
        """Запускає головний цикл роботи калькулятора."""
        print("Калькулятор запущено.")
        logging.info("Програму калькулятор запущено.")

        while True:
            try:
                op, a, b = self.input_handler.get_user_data()
                if op is None:
                    print("Роботу калькулятора завершено.")
                    logging.info("Користувач завершив роботу програми.")
                    break

                result = self.calculate(op, a, b)
                print(f"Результат: {result}")

            except KeyboardInterrupt:
                print("\nПрограму перервано користувачем.")
                logging.warning("Програму примусово перервано (KeyboardInterrupt).")
                break
            except Exception as e:
                print(f"Виникла непередбачена помилка: {e}")
                logging.error(f"Непередбачена помилка: {e}")


if __name__ == "__main__":
    app = Calculator()
    app.run()