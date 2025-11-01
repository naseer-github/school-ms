from ..models import Student
import sys

def student_menu():
    """Menu for managing student records."""
    try:
        student = Student()
        print("Connected to the database successfully!")

        while True:
            print("\n=== Student Management Menu ===")
            print("1. Add Student")
            print("2. View Students")
            print("3. Update Student")
            print("4. Delete Student")
            print("5. Exit")

            choice = input("Enter your choice (1-5): ")

            if choice == "1":
                name = input("Enter name: ")
                city = input("Enter city: ")
                address = input("Enter address: ")
                phone = input("Enter phone: ")
                email = input("Enter email: ")
                dob = input("Enter date of birth (YYYY-MM-DD): ")
                enroll_date = input("Enter enrollment date (YYYY-MM-DD): ")
                username = input("Enter username: ")
                password = input("Enter password: ")

                student.add_student(name, city, address, phone, email, dob, enroll_date, username, password)

            elif choice == "2":
                student.view_students()

            elif choice == "3":
                student_id = input("Enter Student ID to update: ")
                print("Leave field empty if you don’t want to change it.\n")

                fields = {
                    "student_name": "New name: ",
                    "student_city": "New city: ",
                    "student_address": "New address: ",
                    "student_phone": "New phone: ",
                    "student_email": "New email: ",
                    "date_of_birth": "New date of birth (YYYY-MM-DD): ",
                    "enrollment_date": "New enrollment date (YYYY-MM-DD): ",
                    "username": "New username: ",
                    "password": "New password: "
                }

                updated_any = False
                for field, prompt in fields.items():
                    new_value = input(prompt)
                    if new_value.strip():
                        success = student.update_student(student_id, field, new_value)
                        if success:
                            updated_any = True

                if updated_any:
                    print("\nStudent updated successfully!")
                else:
                    print("\nNo changes were made.")

            elif choice == "4":
                student_id = input("Enter Student ID to delete: ")
                student.delete_student(student_id)

            elif choice == "5":
                print("Exiting Student Menu...")
                student.close()
                break

            else:
                print("Invalid choice! Please try again.")

    except Exception as e:
        print(f"Error: Could not connect to database.\nDetails: {e}")
        sys.exit(1)


if __name__ == "__main__":
    student_menu()
