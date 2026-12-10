from sys import argv
from pathlib import Path
from file_manager import FileManager
from student import Student
from student_list import StudentList

DEFAULT_CSV = Path(__file__).parent / "lab2.csv"

def add_student_ui(student_list: StudentList) -> None:
    name = input("Please enter student name: ").strip()
    phone = input("Please enter student phone: ").strip()
    email = input("Please enter student email: ").strip()
    group = input("Please enter student group: ").strip()

    pos = student_list.add(Student(name, phone, email, group))
    print(f"New element has been added at position {pos}")


def update_student_ui(student_list: StudentList) -> None:
    target_name = input("Please enter name to be updated: ").strip()
    current_index = student_list.find_index_by_name(target_name)
    if current_index == -1:
        print("Element was not found")
        return

    current_student = student_list.students[current_index]
    print(f"Current data -> {current_student}")

    new_name = input(f"Enter new name [{current_student.name}]: ")
    new_phone = input(f"Enter new phone [{current_student.phone}]: ")
    new_email = input(f"Enter new email [{current_student.email}]: ")
    new_group = input(f"Enter new group [{current_student.group}]: ")

    student_list.update(target_name, new_name, new_phone, new_email, new_group)
    print("Element has been updated")


def delete_student_ui(student_list: StudentList) -> None:
    name = input("Please enter name to be deleted: ").strip()
    deleted_pos = student_list.delete(name)
    if deleted_pos == -1:
        print("Element was not found")
    else:
        print(f"Delete position {deleted_pos}")


def main() -> None:
  
    csv_file_path = argv[1] if len(argv) > 1 else DEFAULT_CSV

    file_manager = FileManager(csv_file_path)
    try:
        student_list = file_manager.load_students()
        print(f"Loaded {len(student_list)} records from {file_manager.file_path}")
    except FileNotFoundError as exc:
        print(exc)
        student_list = StudentList()

    while True:
        choice = input(
            "Please specify the action [ C create, U update, D delete, P print, X exit ]: "
        ).strip()
        match choice:
            case "C" | "c":
                print("New element will be created:")
                add_student_ui(student_list)
                student_list.print_all()
            case "U" | "u":
                print("Existing element will be updated:")
                update_student_ui(student_list)
                student_list.print_all()
            case "D" | "d":
                print("Element will be deleted:")
                delete_student_ui(student_list)
                student_list.print_all()
            case "P" | "p":
                print("List will be printed:")
                student_list.print_all()
            case "X" | "x":
                file_manager.save_students(student_list)
                print(f"Data saved to {file_manager.file_path}. Exit()")
                break
            case _:
                print("Wrong choice")


if __name__ == "__main__":
    main()