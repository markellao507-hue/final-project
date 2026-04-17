students = []

# ---------- FUNCTIONS ----------

def add_student():
    print("\n--- Add Student ---")
    name = input("Name: ")
    student_id = input("Student ID: ")
    course = input("Course: ")

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "grades": {}
    }

    students.append(student)
    print("✅ Student added!\n")


def find_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def enter_grades():
    print("\n--- Enter Grades ---")
    student_id = input("Enter Student ID: ")
    student = find_student(student_id)

    if student:
        while True:
            subject = input("Subject (type 'done' to stop): ")
            if subject.lower() == "done":
                break

            try:
                grade = float(input("Grade: "))
                student["grades"][subject] = grade
            except:
                print("❌ Invalid grade.")

        print("✅ Grades saved!\n")
    else:
        print("❌ Student not found.\n")


def compute_average(grades):
    if len(grades) == 0:
        return 0
    return sum(grades.values()) / len(grades)


def display_students():
    print("\n--- Student List ---")

    if not students:
        print("No records found.\n")
        return

    for student in students:
        avg = compute_average(student["grades"])
        remarks = "Pass" if avg >= 75 else "Fail"

        print(f"""
ID: {student['id']}
Name: {student['name']}
Course: {student['course']}
Average: {avg:.2f}
Remarks: {remarks}
---------------------------
""")


def search_student():
    print("\n--- Search Student ---")
    student_id = input("Enter ID: ")
    student = find_student(student_id)

    if student:
        avg = compute_average(student["grades"])
        remarks = "Pass" if avg >= 75 else "Fail"

        print(f"""
FOUND:
Name: {student['name']}
Course: {student['course']}
Average: {avg:.2f}
Remarks: {remarks}
""")
    else:
        print("❌ Student not found.\n")


def update_student():
    print("\n--- Update Student ---")
    student_id = input("Enter ID: ")
    student = find_student(student_id)

    if student:
        print("Leave blank if no change.")
        name = input("New Name: ")
        course = input("New Course: ")

        if name:
            student["name"] = name
        if course:
            student["course"] = course

        print("✅ Updated successfully!\n")
    else:
        print("❌ Student not found.\n")


def delete_student():
    print("\n--- Delete Student ---")
    student_id = input("Enter ID: ")
    student = find_student(student_id)

    if student:
        students.remove(student)
        print("🗑️ Deleted successfully!\n")
    else:
        print("❌ Student not found.\n")


# ---------- MAIN MENU ----------

def main():
    while True:
        print("""
====== STUDENT RECORD SYSTEM ======
1. Add Student
2. Enter Grades
3. Display Students
4. Search Student
5. Update Student
6. Delete Student
7. Exit
==================================
""")

        choice = input("Choose option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            enter_grades()
        elif choice == "3":
            display_students()
        elif choice == "4":
            search_student()
        elif choice == "5":
            update_student()
        elif choice == "6":
            delete_student()
        elif choice == "7":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice.\n")


# RUN PROGRAM
main()