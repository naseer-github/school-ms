from ..models import Teacher
import sys

def teacher_menu():
    try:
        teacher = Teacher()
        print("Connected to the database successfully!")

        while True:
            print("\n=== Teacher Management Menu ===")
            print("1. Add Teacher")
            print("2. View Teachers")
            print("3. Update Teacher")
            print("4. Delete Teacher")
            print("5. Exit")

            choice = input("Enter your choice (1-5): ")

            if choice == "1":
                name = input("Enter name: ")
                city = input("Enter city: ")
                address = input("Enter address: ")
                phone = input("Enter phone: ")
                email = input("Enter email: ")
                qualification = input("Enter qualification: ")
                joining_date = input("Enter joining date (YYYY-MM-DD): ")
                username = input("Enter username: ")
                password = input("Enter password: ")

                teacher.add_teacher(name, city, address, phone, email, qualification, joining_date, username, password)

            elif choice == "2":
                teacher.view_teachers()

            elif choice == "3":
                teacher_id = input("Enter Teacher ID to update: ")
                print("Leave field empty if you don’t want to change it.\n")

                fields = {
                    "teacher_name": "New name: ",
                    "teacher_city": "New city: ",
                    "teacher_address": "New address: ",
                    "teacher_phone": "New phone: ",
                    "teacher_email": "New email: ",
                    "qualification": "New qualification: ",
                    "joining_date": "New joining date (YYYY-MM-DD): ",
                    "username": "New username: ",
                    "password": "New password: "
                }

                updated_any = False
                for field, prompt in fields.items():
                    new_value = input(prompt)
                    if new_value.strip():
                        success = teacher.update_teacher(teacher_id, field, new_value)
                        if success:
                            updated_any = True

                if updated_any:
                    print("\nTeacher updated successfully!")
                else:
                    print("\nNo changes were made.")

            elif choice == "4":
                teacher_id = input("Enter Teacher ID to delete: ")
                teacher.delete_teacher(teacher_id)

            elif choice == "5":
                print("Exiting Teacher Menu...")
                teacher.close()
                break

            else:
                print("Invalid choice! Please try again.")

    except Exception as e:
        print(f"Error: Could not connect to database.\nDetails: {e}")
        sys.exit(1)


if __name__ == "__main__":
    teacher_menu()
