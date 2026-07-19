from student import *

def setup_function():
    students.clear()

def test_add_student():
    add_student(1, "Mayank", 20)
    assert search_student(1)["name"] == "Mayank"
    assert search_student(1)["age"] == 20

def test_remove_student():
    add_student(1, "Mayank", 20)
    remove_student(1)
    assert search_student(1) is None

def test_search_existing():
    add_student(2, "Rahul", 21)
    result = search_student(2)
    assert result["name"] == "Rahul"
    assert result["age"] == 21

def test_search_missing():
    assert search_student(10) is None

def test_update_name():
    add_student(1, "Mayank", 20)
    update_student(1, name="Taral")
    assert search_student(1)["name"] == "Taral"

def test_update_age():
    add_student(1, "Mayank", 20)
    update_student(1, age=22)
    assert search_student(1)["age"] == 22

def test_remove_invalid():
    assert remove_student(99) == False

def test_duplicate_student():
    add_student(1, "Mayank", 20)
    result = add_student(1, "Rahul", 21)
    assert result == False

def test_update_invalid():
    result = update_student(5, name="ABC")
    assert result == False

def test_multiple_students():
    add_student(1, "A", 18)
    add_student(2, "B", 19)

    assert search_student(1)["name"] == "A"
    assert search_student(2)["name"] == "B"