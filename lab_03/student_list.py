from student import Student


class StudentList:
    """Manages a sorted list of Student objects."""

    def __init__(self, students: list[Student] | None = None) -> None:
        self.students: list[Student] = []
        if students:
            for student in students:
                self.add(student)

    def find_insert_position(self, name: str) -> int:
        """Find index to keep self.students sorted by student name."""
        insert_position = 0
        for item in self.students:
            if name > item.name:
                insert_position += 1
            else:
                break
        return insert_position

    def find_index_by_name(self, name: str) -> int:
        """Return index of student with matching name, or -1 if not found."""
        for index, item in enumerate(self.students):
            if item.name == name:
                return index
        return -1

    def add(self, student: Student) -> int:
        """Add a Student object in sorted order and return insert position."""
        clean_student = Student(
            student.name, student.phone, student.email, student.group
        )
        pos = self.find_insert_position(clean_student.name)
        self.students.insert(pos, clean_student)
        return pos

    def update(
        self,
        target_name: str,
        new_name: str = "",
        new_phone: str = "",
        new_email: str = "",
        new_group: str = "",
    ) -> bool:
        """Update existing student attributes and keep the list sorted."""
        current_index = self.find_index_by_name(target_name)
        if current_index == -1:
            return False

        current_student = self.students[current_index]
        updated_student = Student(
            name=new_name.strip() or current_student.name,
            phone=new_phone.strip() or current_student.phone,
            email=new_email.strip() or current_student.email,
            group=new_group.strip() or current_student.group,
        )

        del self.students[current_index]
        self.add(updated_student)
        return True

    def delete(self, target_name: str) -> int:
        """Delete student by name. Returns deleted index or -1 if not found."""
        delete_position = self.find_index_by_name(target_name)
        if delete_position == -1:
            return -1
        del self.students[delete_position]
        return delete_position

    def __len__(self) -> int:
        return len(self.students)

    def __iter__(self):
        return iter(self.students)

    def print_all(self) -> None:
        if not self.students:
            print("List is empty")
            return

        for idx, student in enumerate(self.students, start=1):
            print(f"{idx}. {student}")