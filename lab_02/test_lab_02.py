from pathlib import Path
from lab_02 import (
    add_student,
    delete_student,
    find_insert_position,
    load_students_from_csv,
    save_students_to_csv,
    update_student,
)


def sample_students() -> list[dict]:
    # Відсортований список за полем "name": Beb -> Hrihoriy -> Koko
    return [
        {"name": "Beb", "phone": "0631111111", "email": "beb@test.com", "group": "KN-21"},
        {"name": "Hrihoriy", "phone": "0633333333", "email": "hrihoriy@test.com", "group": "KN-22"},
        {"name": "Koko", "phone": "0632222222", "email": "koko@test.com", "group": "KN-21"},
    ]


def test_find_insert_position():
    items = sample_students()
    assert find_insert_position("Andriy", items) == 0
    assert find_insert_position("Maha", items) == 3
    assert find_insert_position("ZZZ", items) == 3


def test_add_student_keeps_sorted():
    items = sample_students()
    pos = add_student(items, "Maha", "0634444444", "maha@test.com", "KN-21")
    assert pos == 3
    assert [s["name"] for s in items] == ["Beb", "Hrihoriy", "Koko", "Maha"]
    assert items[3]["email"] == "maha@test.com"


def test_update_student_resorts_when_name_changes():
    items = sample_students()
    updated = update_student(
        items,
        target_name="Beb",
        new_name="Mila",
        new_phone="",
        new_email="mila@test.com",
        new_group="",
    )
    assert updated is True
    assert [s["name"] for s in items] == ["Hrihoriy", "Koko", "Mila"]
    mila = next(s for s in items if s["name"] == "Mila")
    assert mila["phone"] == "0631111111"
    assert mila["email"] == "mila@test.com"
    assert mila["group"] == "KN-21"


def test_update_student_not_found():
    items = sample_students()
    assert update_student(items, "Ghost", "New", "123", "a@b.c", "G1") is False
    assert [s["name"] for s in items] == ["Beb", "Hrihoriy", "Koko"]


def test_delete_student():
    items = sample_students()
    deleted_idx = delete_student(items, "Koko")
    assert deleted_idx == 2
    assert [s["name"] for s in items] == ["Beb", "Hrihoriy"]
    assert delete_student(items, "Koko") == -1


def test_load_and_save_csv(tmp_path: Path):
    csv_path = tmp_path / "students.csv"
    csv_path.write_text(
        "name,phone,email,group\n"
        "Koko,0632222222,koko@test.com,KN-21\n"
        "Beb,0631111111,beb@test.com,KN-21\n"
        "Hrihoriy,0633333333,hrihoriy@test.com,KN-22\n",
        encoding="utf-8",
    )

    loaded = load_students_from_csv(csv_path)
    assert [s["name"] for s in loaded] == ["Beb", "Hrihoriy", "Koko"]

    add_student(loaded, "Anna", "0630000000", "anna@test.com", "KN-21")
    save_students_to_csv(csv_path, loaded)

    reloaded = load_students_from_csv(csv_path)
    assert [s["name"] for s in reloaded] == ["Anna", "Beb", "Hrihoriy", "Koko"]
    assert reloaded[0]["group"] == "KN-21"