import csv
from pathlib import Path
from sys import argv

FIELDNAMES = ["name", "phone", "email", "group"]

DEFAULT_CSV = Path(__file__).parent / "lab2.csv"

def find_insert_position(name: str, items: list[dict]) -> int:
    """Find index to keep the list sorted by student name."""
    insert_position = 0
    for item in items:
        if name > item["name"]:
            insert_position += 1
        else:
            break
    return insert_position


def find_student_index(name: str, items: list[dict]) -> int:
    """Return index of student with matching name, or -1 if not found."""
    for index, item in enumerate(items):
        if item["name"] == name:
            return index
    return -1


def add_student(
    items: list[dict], name: str, phone: str, email: str, group: str
) -> int:
    """Add student to items in sorted order and return insert position."""
    new_item = {
        "name": name.strip(),
        "phone": phone.strip(),
        "email": email.strip(),
        "group": group.strip(),
    }
    pos = find_insert_position(new_item["name"], items)
    items.insert(pos, new_item)
    return pos


def update_student(
    items: list[dict],
    target_name: str,
    new_name: str,
    new_phone: str,
    new_email: str,
    new_group: str,
) -> bool:
    """Update existing student and keep the list sorted. Returns True if updated."""
    current_index = find_student_index(target_name, items)
    if current_index == -1:
        return False

    current_item = items[current_index]
    updated_item = {
        "name": new_name.strip() or current_item["name"],
        "phone": new_phone.strip() or current_item["phone"],
        "email": new_email.strip() or current_item["email"],
        "group": new_group.strip() or current_item["group"],
    }

    del items[current_index]
    pos = find_insert_position(updated_item["name"], items)
    items.insert(pos, updated_item)
    return True


def delete_student(items: list[dict], target_name: str) -> int:
    """Delete student by name. Returns deleted index or -1 if not found."""
    delete_position = find_student_index(target_name, items)
    if delete_position == -1:
        return -1
    del items[delete_position]
    return delete_position


def load_students_from_csv(file_path: str | Path) -> list[dict]:
    """Load students from a CSV file and return a list sorted by name."""
    loaded: list[dict] = []
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {path}")

    with open(path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            name = (row.get("name") or "").strip()
            if not name:
                continue
            add_student(
                loaded,
                name=name,
                phone=(row.get("phone") or "").strip(),
                email=(row.get("email") or "").strip(),
                group=(row.get("group") or "").strip(),
            )
    return loaded


def save_students_to_csv(file_path: str | Path, items: list[dict]) -> None:
    """Save students list to a CSV file."""
    path = Path(file_path)
    with open(path, mode="w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        for item in items:
            writer.writerow(
                {
                    "name": item["name"],
                    "phone": item["phone"],
                    "email": item["email"],
                    "group": item["group"],
                }
            )


def print_all_list(items: list[dict]) -> None:
    if not items:
        print("List is empty")
        return

    for idx, elem in enumerate(items, start=1):
        print(
            f"{idx}. Name: {elem['name']}, "
            f"Phone: {elem['phone']}, "
            f"Email: {elem['email']}, "
            f"Group: {elem['group']}"
        )


def add_new_element_ui(items: list[dict]) -> None:
    name = input("Please enter student name: ").strip()
    phone = input("Please enter student phone: ").strip()
    email = input("Please enter student email: ").strip()
    group = input("Please enter student group: ").strip()

    pos = add_student(items, name, phone, email, group)
    print(f"New element has been added at position {pos}")


def update_element_ui(items: list[dict]) -> None:
    target_name = input("Please enter name to be updated: ").strip()
    current_index = find_student_index(target_name, items)
    if current_index == -1:
        print("Element was not found")
        return

    current_item = items[current_index]
    print(
        f"Current data -> Name: {current_item['name']}, "
        f"Phone: {current_item['phone']}, "
        f"Email: {current_item['email']}, "
        f"Group: {current_item['group']}"
    )

    new_name = input(f"Enter new name [{current_item['name']}]: ")
    new_phone = input(f"Enter new phone [{current_item['phone']}]: ")
    new_email = input(f"Enter new email [{current_item['email']}]: ")
    new_group = input(f"Enter new group [{current_item['group']}]: ")

    update_student(items, target_name, new_name, new_phone, new_email, new_group)
    print("Element has been updated")


def delete_element_ui(items: list[dict]) -> None:
    name = input("Please enter name to be deleted: ").strip()
    deleted_pos = delete_student(items, name)
    if deleted_pos == -1:
        print("Element was not found")
    else:
        print(f"Delete position {deleted_pos}")


def main() -> None:
    # Якщо аргумент не передано (запуск кнопкою) — беремо lab2.csv поруч зі скриптом
    csv_file_path = argv[1] if len(argv) > 1 else str(DEFAULT_CSV)

    try:
        students = load_students_from_csv(csv_file_path)
        print(f"Loaded {len(students)} records from {csv_file_path}")
    except FileNotFoundError as exc:
        print(exc)
        students = []

    while True:
        choice = input(
            "Please specify the action [ C create, U update, D delete, P print, X exit ]: "
        ).strip()
        match choice:
            case "C" | "c":
                print("New element will be created:")
                add_new_element_ui(students)
                print_all_list(students)
            case "U" | "u":
                print("Existing element will be updated:")
                update_element_ui(students)
                print_all_list(students)
            case "D" | "d":
                print("Element will be deleted:")
                delete_element_ui(students)
                print_all_list(students)
            case "P" | "p":
                print("List will be printed:")
                print_all_list(students)
            case "X" | "x":
                save_students_to_csv(csv_file_path, students)
                print(f"Data saved to {csv_file_path}. Exit()")
                break
            case _:
                print("Wrong choice")


if __name__ == "__main__":
    main()