import requests

SUPPORTED_CURRENCIES = ("EUR", "USD", "PLN")
NBU_API_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"

def get_exchange_rate(currency_code):
    """Отримує актуальний курс обраної валюти до гривні через API НБУ."""
    params = {
        "valcode": currency_code,
        "json": ""
    }
    try:
        response = requests.get(NBU_API_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data:
            return data[0]["rate"], data[0]["exchangedate"]
        else:
            raise ValueError("API НБУ повернуло порожній результат.")
            
    except requests.RequestException as e:
        print(f"Помилка під час запиту до API НБУ: {e}")
        return None, None

def get_currency():
    """Запитує у користувача тип валюти зі списку дозволених."""
    while True:
        currency = input(f"Введіть валюту ({', '.join(SUPPORTED_CURRENCIES)}): ").strip().upper()
        if currency in SUPPORTED_CURRENCIES:
            return currency
        print("Помилка: непідтримувана валюта. Оберіть EUR, USD або PLN.")

def get_amount():
    """Запитує у користувача суму для конвертації."""
    while True:
        try:
            amount = float(input("Введіть суму для конвертації: "))
            if amount < 0:
                print("Помилка: сума не може бути від'ємною.")
                continue
            return amount
        except ValueError:
            print("Помилка: введено не число. Спробуйте ще раз.")

def main():
    currency = get_currency()
    amount = get_amount()
    
    rate, date = get_exchange_rate(currency)
    
    if rate is not None:
        result_uah = amount * rate
        print(f"\nОфіційний курс НБУ на {date}: 1 {currency} = {rate:.4f} UAH")
        print(f"Результат: {amount:.2f} {currency} = {result_uah:.2f} UAH")

if __name__ == "__main__":
    main()