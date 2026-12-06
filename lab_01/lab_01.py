# Просортований список студентів (name, phone, email, group)
students = [
    {"name": "Beb", "phone": "0631234567", "email": "beb@example.com", "group": "CB-101"},
    {"name": "Koko", "phone": "0631234568", "email": "koko@example.com", "group": "CB-101"},
    {"name": "Hrihoriy", "phone": "0631234569", "email": "hrihoriy@example.com", "group": "CB-102"},
    {"name": "Maha", "phone": "0631234570", "email": "maha@example.com", "group": "CB-102"},
]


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


def printAllList() -> None:
    if not students:
        print("List is empty")
        return

    for idx, elem in enumerate(students, start=1):
        str_for_print = (
            f"{idx}. Name: {elem['name']}, "
            f"Phone: {elem['phone']}, "
            f"Email: {elem['email']}, "
            f"Group: {elem['group']}"
        )
        print(str_for_print)


def addNewElement() -> None:
    name = input("Please enter student name: ").strip()
    phone = input("Please enter student phone: ").strip()
    email = input("Please enter student email: ").strip()
    group = input("Please enter student group: ").strip()

    new_item = {
        "name": name,
        "phone": phone,
        "email": email,
        "group": group,
    }

    insert_position = find_insert_position(name, students)
    students.insert(insert_position, new_item)
    print(f"New element has been added at position {insert_position}")


def deleteElement() -> None:
    name = input("Please enter name to be deleted: ").strip()
    delete_position = find_student_index(name, students)

    if delete_position == -1:
        print("Element was not found")
    else:
        print("Delete position " + str(delete_position))
        del students[delete_position]
        print("Element has been deleted")


def updateElement() -> None:
    target_name = input("Please enter name to be updated: ").strip()
    current_index = find_student_index(target_name, students)

    if current_index == -1:
        print("Element was not found")
        return

    current_item = students[current_index]
    print(
        f"Current data -> Name: {current_item['name']}, "
        f"Phone: {current_item['phone']}, "
        f"Email: {current_item['email']}, "
        f"Group: {current_item['group']}"
    )

    # Press Enter to keep existing value, or enter a new value
    new_name = input(f"Enter new name [{current_item['name']}]: ").strip() or current_item["name"]
    new_phone = input(f"Enter new phone [{current_item['phone']}]: ").strip() or current_item["phone"]
    new_email = input(f"Enter new email [{current_item['email']}]: ").strip() or current_item["email"]
    new_group = input(f"Enter new group [{current_item['group']}]: ").strip() or current_item["group"]

    # Remove old record and insert updated record in sorted position
    del students[current_index]

    updated_item = {
        "name": new_name,
        "phone": new_phone,
        "email": new_email,
        "group": new_group,
    }

    insert_position = find_insert_position(new_name, students)
    students.insert(insert_position, updated_item)
    print(f"Element has been updated and placed at position {insert_position}")


def main() -> None:
    while True:
        choice = input("Please specify the action [ C create, U update, D delete, P print, X exit ]: ").strip()
        match choice:
            case "C" | "c":
                print("New element will be created:")
                addNewElement()
                printAllList()
            case "U" | "u":
                print("Existing element will be updated:")
                updateElement()
                printAllList()
            case "D" | "d":
                print("Element will be deleted:")
                deleteElement()
                printAllList()
            case "P" | "p":
                print("List will be printed:")
                printAllList()
            case "X" | "x":
                print("Exit()")
                break
            case _:
                print("Wrong choice")


if __name__ == "__main__":
    main()