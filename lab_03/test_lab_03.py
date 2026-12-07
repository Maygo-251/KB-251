from pathlib import Path
import pytest

from file_manager import FileManager
from student import Student
from student_list import StudentList


def build_sample_list() -> StudentList:
    return StudentList(
        [
            Student("Koko", "0632222222", "koko@test.com", "KN-21"),
            Student("Beb", "0631111111", "beb@test.com", "KN-21"),
            Student("Hrihoriy", "0633333333", "hrihoriy@test.com", "KN-22"),
        ]
    )


def test_student_attributes_and_dict():
    student = Student("  Beb  ", " 0631111111 ", " beb@test.com ", " KN-21 ")
    assert isinstance(student, Student)
    assert student.name == "Beb"
    assert student.to_dict() == {
        "name": "Beb",
        "phone": "0631111111",
        "email": "beb@test.com",
        "group": "KN-21",
    }


def test_student_list_stores_student_objects_sorted():
    s_list = build_sample_list()
    assert all(isinstance(item, Student) for item in s_list)
    assert [s.name for s in s_list] == ["Beb", "Hrihoriy", "Koko"]


def test_add_student_keeps_sorted():
    s_list = build_sample_list()
    pos = s_list.add(Student("Maha", "0634444444", "maha@test.com", "KN-21"))
    assert pos == 3
    assert [s.name for s in s_list] == ["Beb", "Hrihoriy", "Koko", "Maha"]


def test_update_student_resorts_and_keeps_unchanged_fields():
    s_list = build_sample_list()
    updated = s_list.update(
        target_name="Beb",
        new_name="Mila",
        new_phone="",
        new_email="mila@test.com",
        new_group="",
    )
    assert updated is True
    assert [s.name for s in s_list] == ["Hrihoriy", "Koko", "Mila"]
    mila = s_list.students[s_list.find_index_by_name("Mila")]
    assert mila.phone == "0631111111"
    assert mila.email == "mila@test.com"
    assert mila.group == "KN-21"


def test_update_student_not_found():
    s_list = build_sample_list()
    assert s_list.update("Ghost", "New", "123", "a@b.c", "G1") is False
    assert [s.name for s in s_list] == ["Beb", "Hrihoriy", "Koko"]


def test_delete_student():
    s_list = build_sample_list()
    deleted_idx = s_list.delete("Koko")
    assert deleted_idx == 2
    assert [s.name for s in s_list] == ["Beb", "Hrihoriy"]
    assert s_list.delete("Koko") == -1


def test_file_manager_load_and_save(tmp_path: Path):
    csv_path = tmp_path / "students.csv"
    csv_path.write_text(
        "name,phone,email,group\n"
        "Koko,0632222222,koko@test.com,KN-21\n"
        "Beb,0631111111,beb@test.com,KN-21\n"
        "Hrihoriy,0633333333,hrihoriy@test.com,KN-22\n",
        encoding="utf-8",
    )

    fm = FileManager(csv_path)
    loaded = fm.load_students()
    assert isinstance(loaded, StudentList)
    assert [s.name for s in loaded] == ["Beb", "Hrihoriy", "Koko"]

    loaded.add(Student("Anna", "0630000000", "anna@test.com", "KN-21"))
    fm.save_students(loaded)

    reloaded = fm.load_students()
    assert [s.name for s in reloaded] == ["Anna", "Beb", "Hrihoriy", "Koko"]
    assert reloaded.students[0].group == "KN-21"


def test_file_manager_missing_file(tmp_path: Path):
    fm = FileManager(tmp_path / "missing.csv")
    with pytest.raises(FileNotFoundError):
        fm.load_students()