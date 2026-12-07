import csv
from pathlib import Path

from student import Student
from student_list import StudentList


class FileManager:
    """Handles loading and saving StudentList data in CSV format."""

    FIELDNAMES = ["name", "phone", "email", "group"]

    def __init__(self, file_path: str | Path) -> None:
        self.file_path = Path(file_path)

    def load_students(self) -> StudentList:
        """Load students from CSV file into a sorted StudentList."""
        student_list = StudentList()

        if not self.file_path.exists():
            raise FileNotFoundError(f"CSV file not found: {self.file_path}")

        with open(self.file_path, mode="r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                name = (row.get("name") or "").strip()
                if not name:
                    continue
                student = Student(
                    name=name,
                    phone=(row.get("phone") or "").strip(),
                    email=(row.get("email") or "").strip(),
                    group=(row.get("group") or "").strip(),
                )
                student_list.add(student)

        return student_list

    def save_students(self, student_list: StudentList) -> None:
        """Save all Student objects from StudentList to CSV file."""
        with open(self.file_path, mode="w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=self.FIELDNAMES)
            writer.writeheader()
            for student in student_list:
                writer.writerow(student.to_dict())