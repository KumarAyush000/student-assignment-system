from utils.file_handler import load_data, save_data
from models.student import Student

STUDENT_FILE = "data/students.json"


def add_student(student_id, name, age, grade):

    students = load_data(STUDENT_FILE)

    new_student = Student(student_id, name, age, grade)

    students.append(new_student.to_dict())

    save_data(STUDENT_FILE, students)

    print("Student added successfully!")


def view_students():

    students = load_data(STUDENT_FILE)

    if not students:
        print("No students found.")
        return

    for s in students:
        print(s)