import sqlite3

connection = sqlite3.connect("students.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    email TEXT NOT NULL,
    department TEXT NOT NULL,
    marks REAL NOT NULL
)
""")

connection.commit()


def add_student(name, age, email, department, marks):
    cursor.execute("""
        INSERT INTO students
        (name, age, email, department, marks)
        VALUES (?, ?, ?, ?, ?)
    """, (name, age, email, department, marks))

    connection.commit()

    print("Student added successfully!")


def view_students():
    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    if not students:
        print("No students found.")
        return

    print("\n--- Student List ---")

    for student in students:
        print(
            f"ID: {student[0]} | "
            f"Name: {student[1]} | "
            f"Age: {student[2]} | "
            f"Email: {student[3]} | "
            f"Department: {student[4]} | "
            f"Marks: {student[5]}"
        )


def search_student(student_id):
    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("\n--- Student Found ---")
        print(f"ID: {student[0]}")
        print(f"Name: {student[1]}")
        print(f"Age: {student[2]}")
        print(f"Email: {student[3]}")
        print(f"Department: {student[4]}")
        print(f"Marks: {student[5]}")
    else:
        print("Student not found.")


def update_student(student_id, name, age, email, department, marks):
    cursor.execute("""
        UPDATE students
        SET name = ?,
            age = ?,
            email = ?,
            department = ?,
            marks = ?
        WHERE id = ?
    """, (name, age, email, department, marks, student_id))

    connection.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found.")


def delete_student(student_id):
    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    connection.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found.")