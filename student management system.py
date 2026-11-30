
import json
import os

FILE_NAME = "students.json"


class StudentManagementSystem:

    def __init__(self):
        self.students = self.load_data()

    # Load student records
    def load_data(self):
        if os.path.exists(FILE_NAME):
            try:
                with open(FILE_NAME, "r") as file:
                    return json.load(file)
            except json.JSONDecodeError:
                return []
        return []

    # Save student records
    def save_data(self):
        with open(FILE_NAME, "w") as file:
            json.dump(self.students, file, indent=4)

    # Add a new student
    def add_student(self):
        name = input("Enter student name: ").strip()
        roll_no = input("Enter roll number: ").strip()
        course = input("Enter course: ").strip()

        if not name or not roll_no or not course:
            print("All fields are required!")
            return

        if any(s["roll_no"] == roll_no for s in self.students):
            print("Roll number already exists!")
            return

        student = {
            "name": name,
            "roll_no": roll_no,
            "course": course
        }

        self.students.append(student)
        self.save_data()

        print("Student added successfully!")

    # Display all students
    def view_students(self):
        if not self.students:
            print("No student records found.")
            return

        print("\n--- STUDENT RECORDS ---")

        for student in self.students:
            print("-----------------------")
            print("Name:", student["name"])
            print("Roll No:", student["roll_no"])
            print("Course:", student["course"])

    # Search student by roll number
    def search_student(self):
        roll_no = input("Enter roll number: ").strip()

        for student in self.students:
            if student["roll_no"] == roll_no:
                print("\nStudent Found!")
                print("Name:", student["name"])
                print("Roll No:", student["roll_no"])
                print("Course:", student["course"])
                return

        print("Student not found!")

    # Update student information
    def update_student(self):
        roll_no = input("Enter roll number to update: ").strip()

        for student in self.students:
            if student["roll_no"] == roll_no:

                name = input("Enter new name: ").strip()
                course = input("Enter new course: ").strip()

                if name:
                    student["name"] = name

                if course:
                    student["course"] = course

                self.save_data()
                print("Student updated successfully!")
                return

        print("Student not found!")

    # Delete student record
    def delete_student(self):
        roll_no = input("Enter roll number to delete: ").strip()

        for student in self.students:
            if student["roll_no"] == roll_no:
                self.students.remove(student)
                self.save_data()
                print("Student deleted successfully!")
                return

        print("Student not found!")

    # Main menu
    def menu(self):

        while True:
            print("\n==============================")
            print("   STUDENT MANAGEMENT SYSTEM")
            print("==============================")
            print("1. Add Student")
            print("2. View Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Exit")

            choice = input("\nEnter your choice: ")

            if choice == "1":
                self.add_student()

            elif choice == "2":
                self.view_students()

            elif choice == "3":
                self.search_student()

            elif choice == "4":
                self.update_student()

            elif choice == "5":
                self.delete_student()

            elif choice == "6":
                print("Thank you for using the system!")
                break

            else:
                print("Invalid choice! Please try again.")


# Run the application
if __name__ == "__main__":
    system = StudentManagementSystem()
    system.menu()
