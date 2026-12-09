# Student Attendance Management System

def mark_attendance(student_name, status):
    return student_name != "" and status in ["Present", "Absent"]


def test_valid_attendance():
    assert mark_attendance("Snehal", "Present") == True


def test_absent_attendance():
    assert mark_attendance("Rahul", "Absent") == True


def test_empty_student_name():
    assert mark_attendance("", "Present") == False


def test_invalid_status():
    assert mark_attendance("Priya", "Holiday") == False


def test_valid_student_name():
    student_name = "Snehal"
    assert student_name != ""


def test_attendance_status():
    status = "Present"
    assert status in ["Present", "Absent"]