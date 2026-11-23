class Book:
    def __init__(self, title, author, pages):
        """Ініціалізація атрибутів об'єкта під час створення."""
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        """Красиве виведення для користувача (print)."""
        return f"«{self.title}» — {self.author} ({self.pages} стор.)"

    def __repr__(self):
        """Технічне представлення для розробника."""
        return f"Book(title='{self.title}', author='{self.author}', pages={self.pages})"

    def __len__(self):
        """Повертає кількість сторінок при виклику len()."""
        return self.pages

    def __eq__(self, other):
        """Перевірка на рівність за назвою та автором."""
        if not isinstance(other, Book):
            return False
        return self.title == other.title and self.author == other.author

    def __lt__(self, other):
        """Порівняння книг за кількістю сторінок (для < та sorted)."""
        return self.pages < other.pages

    def __add__(self, other):
        """Додавання двох книг повертає сумарну кількість сторінок."""
        return self.pages + other.pages


# --- Демонстрація роботи ---

# 1. Виклик __init__
book1 = Book("Кобзар", "Тарас Шевченко", 320)
book2 = Book("Тигролови", "Іван Багряний", 280)
book3 = Book("Кобзар", "Тарас Шевченко", 320)

# 2. Виклик __str__
print("Виведення через print():", book1)

# 3. Виклик __repr__ (автоматично використовується всередині списків)
print("Список книг:", [book1, book2])

# 4. Виклик __len__
print("Кількість сторінок (len):", len(book1))

# 5. Виклик __eq__
print("book1 == book3:", book1 == book3)  # True
print("book1 == book2:", book1 == book2)  # False

# 6. Виклик __lt__
print("book2 < book1:", book2 < book1)    # True (280 < 320)

# 7. Виклик __add__
print("Разом сторінок (book1 + book2):", book1 + book2)