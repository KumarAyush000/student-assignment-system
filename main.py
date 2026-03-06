from services.student_service import add_student, view_students


def menu():

    while True:

        print("\nStudent Management System")
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":

            student_id = input("Enter ID: ")
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            grade = input("Enter Grade: ")

            add_student(student_id, name, age, grade)

        elif choice == "2":
            view_students()

        elif choice == "3":
            print("Exiting program.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()