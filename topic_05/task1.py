import random

def play_game():
    choices = ["stone", "scissor", "paper"]
    
    # Запит вибору користувача з перевіркою коректності
    user_choice = input("Введіть ваш вибір (stone, scissor, paper): ").strip().lower()
    while user_choice not in choices:
        print("Помилка: некоректне значення. Спробуйте ще раз.")
        user_choice = input("Введіть ваш вибір (stone, scissor, paper): ").strip().lower()
    
    # Випадковий вибір комп'ютера
    computer_choice = random.choice(choices)
    print(f"Комп'ютер обрав: {computer_choice}")
    
    # Визначення переможця
    if user_choice == computer_choice:
        print("Результат: Нічия!")
    elif (
        (user_choice == "stone" and computer_choice == "scissor") or
        (user_choice == "scissor" and computer_choice == "paper") or
        (user_choice == "paper" and computer_choice == "stone")
    ):
        print("Результат: Ви перемогли!")
    else:
        print("Результат: Переміг комп'ютер!")

if __name__ == "__main__":
    play_game()