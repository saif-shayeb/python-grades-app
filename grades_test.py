import grades as Grades

names = ["mohammad", "ali", "khaled", "rashed", "salem", "sali", "rama"]
grades = [50, 85, 60, 40, 55, 98, 78]
invalid_names = ["mohammad", "ali", "khaled", "rashed", "salem", "sali", 10]
invalid_grades = ["x", 85, 60, 40, 55, 98, 78]
grade_msg = "invalid grade values grades should be positive numbers between 0 and 100"
names_msg = "invalid name values names should be of type str"
length_msg = "names list and grades list are not the same length"


def test_get_top3_valid_data():
    res = Grades.get_top3(names, grades)
    assert res == [("sali", 98), ("ali", 85), ("rama", 78)]


def test_get_status_valid_data():
    res = Grades.get_students_status(names, grades)
    assert res == {
        "mohammad": "pass",
        "ali": "pass",
        "khaled": "pass",
        "rashed": "fail",
        "salem": "pass",
        "sali": "pass",
        "rama": "pass",
    }


def test_validate_data_both_invalid():
    res = Grades.validate_data(invalid_names, invalid_grades)
    assert res == grade_msg + "\n" + names_msg


def test_validate_data_grades_invalid():
    res = Grades.validate_data(names, invalid_grades)
    assert res == grade_msg


def test_validate_data_names_invalid():
    res = Grades.validate_data(invalid_names, grades)
    assert res == names_msg


def test_validate_data_length_inequal():
    res = Grades.validate_data(names[0:4], grades)
    assert res == length_msg


def test_validate_data_valid():
    res = Grades.validate_data(names, grades)
    assert res == "valid"
