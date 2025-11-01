from ..models import Course
import sys

def course_menu():
    """Menu for managing course records."""
    try:
        course = Course()
        print("Connected to the database successfully!")

        while True:
            print("\n=== Course Management Menu ===")
            print("1. Add Course")
            print("2. View Courses")
            print("3. Update Course")
            print("4. Delete Course")
            print("5. Exit")

            choice = input("Enter your choice (1-5): ")

            if choice == "1":
                name = input("Enter course name: ")
                code = input("Enter course code: ")
                description = input("Enter course description: ")
                teacher_id = input("Enter assigned teacher ID (leave blank if none): ")
                credit_hours = input("Enter credit hours: ")

                teacher_id = int(teacher_id) if teacher_id.strip() else None
                credit_hours = int(credit_hours) if credit_hours.strip() else None

                course.add_course(name, code, description, teacher_id, credit_hours)

            elif choice == "2":
                course.view_courses()

            elif choice == "3":
                course_id = input("Enter Course ID to update: ")
                print("Leave field empty if you don’t want to change it.\n")

                fields = {
                    "course_name": "New name: ",
                    "course_code": "New code: ",
                    "course_description": "New description: ",
                    "teacher_id": "New teacher ID: ",
                    "credit_hours": "New credit hours: "
                }

                updated_any = False
                for field, prompt in fields.items():
                    new_value = input(prompt)
                    if new_value.strip():
                        # Convert to int for teacher_id / credit_hours
                        if field in ["teacher_id", "credit_hours"]:
                            new_value = int(new_value)
                        success = course.update_course(course_id, field, new_value)
                        if success:
                            updated_any = True

                if updated_any:
                    print("\nCourse updated successfully!")
                else:
                    print("\nNo changes were made.")

            elif choice == "4":
                course_id = input("Enter Course ID to delete: ")
                course.delete_course(course_id)

            elif choice == "5":
                print("Exiting Course Menu...")
                course.close()
                break

            else:
                print("Invalid choice! Please try again.")

    except Exception as e:
        print(f"Error: Could not connect to database.\nDetails: {e}")
        sys.exit(1)


if __name__ == "__main__":
    course_menu()
