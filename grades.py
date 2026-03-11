def validate_grades(grades):
    for grade in grades:
        if (not isinstance(grade, (int, float))) or grade < 0 or grade > 100:
            return False
    return True


def validate_names(names):
    for name in names:
        if not isinstance(name, str):
            return False
    return True


def validate_data(names, grades):
    valid_names = validate_names(names)
    valid_grades = validate_grades(grades)
    grade_msg = (
        "invalid grade values grades should be positive numbers between 0 and 100"
    )
    names_msg = "invalid name values names should be of type str"
    if not valid_grades and not valid_names:
        return grade_msg + "\n" + names_msg
    if not valid_grades:
        return grade_msg
    if not valid_names:
        return names_msg

    if len(names) != len(grades):
        return "names list and grades list are not the same length"
    return "valid"


def get_students_status(students_names, students_grades):
    valid_msg = validate_data(students_names, students_grades)
    if valid_msg != "valid":
        return valid_msg
    return {
        students_names[i]: "pass" if students_grades[i] >= 50 else "fail"
        for i in range(len(students_names))
    }


def get_top3(students_names, students_grades):
    valid_msg = validate_data(students_names, students_grades)
    if valid_msg != "valid":
        return valid_msg
    leng = len(students_names)
    student_dict = {students_names[i]: students_grades[i] for i in range(leng)}
    return sorted(student_dict.items(), key=lambda x: x[1], reverse=True)[0:3]


names = ["mohammad", "ali", "khaled", "rashed", "salem", "sali", "rama"]
grades = [50, 85, 60, 40, 55, 98, 78]

print("top3:", get_top3(names, grades))
print("status:", get_students_status(names, grades))
