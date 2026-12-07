class Student:
    """Represents a single student with 4 attributes."""

    def __init__(self, name: str, phone: str, email: str, group: str) -> None:
        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()
        self.group = group.strip()

    def to_dict(self) -> dict[str, str]:
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "group": self.group,
        }

    def __str__(self) -> str:
        return (
            f"Name: {self.name}, "
            f"Phone: {self.phone}, "
            f"Email: {self.email}, "
            f"Group: {self.group}"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Student):
            return NotImplemented
        return (
            self.name == other.name
            and self.phone == other.phone
            and self.email == other.email
            and self.group == other.group
        )