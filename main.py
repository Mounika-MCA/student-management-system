import database


while True:

    print("\n================================")
    print("    STUDENT MANAGEMENT SYSTEM")
    print("================================")

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        name = input("Enter student name: ")
        age = int(input("Enter student age: "))
        email = input("Enter student email: ")
        department = input("Enter student department: ")
        marks = float(input("Enter student marks: "))

        database.add_student(
            name,
            age,
            email,
            department,
            marks
        )

    elif choice == "2":

        database.view_students()

    elif choice == "3":

        student_id = int(input("Enter student ID to search: "))

        database.search_student(student_id)

    elif choice == "4":

        student_id = int(input("Enter student ID to update: "))

        name = input("Enter new student name: ")
        age = int(input("Enter new student age: "))
        email = input("Enter new student email: ")
        department = input("Enter new student department: ")
        marks = float(input("Enter new student marks: "))

        database.update_student(
            student_id,
            name,
            age,
            email,
            department,
            marks
        )

    elif choice == "5":

        student_id = int(input("Enter student ID to delete: "))

        database.delete_student(student_id)

    elif choice == "6":

        print("\nThank you for using Student Management System!")
        break

    else:

        print("\nInvalid choice. Please try again.")