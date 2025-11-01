from ..models import Enrollment
import sys

def enrollment_menu():
    """Menu for managing enrollment records."""
    try:
        enrollment = Enrollment()
        print("Connected to the database successfully!")

        while True:
            print("\n=== Enrollment Management Menu ===")
            print("1. Add Enrollment")
            print("2. View Enrollments")
            print("3. Update Enrollment")
            print("4. Delete Enrollment")
            print("5. Exit")

            choice = input("Enter your choice (1-5): ")

            if choice == "1":
                student_id = input("Enter Student ID: ")
                course_id = input("Enter Course ID: ")
                marks = input("Enter Marks Obtained: ")
                attendance = input("Enter Attendance Percentage: ")
                enrollment.add_enrollment(student_id, course_id, marks, attendance)

            elif choice == "2":
                enrollment.view_enrollments()

            elif choice == "3":
                enrollment_id = input("Enter Enrollment ID to update: ")
                print("Leave field empty if you don’t want to change it.\n")

                fields = {
                    "student_id": "New Student ID: ",
                    "course_id": "New Course ID: ",
                    "marks_obtained": "New Marks Obtained: ",
                    "attendance_percentage": "New Attendance Percentage: "
                }

                updated_any = False
                for field, prompt in fields.items():
                    new_value = input(prompt)
                    if new_value.strip():
                        enrollment.update_enrollment(enrollment_id, field, new_value)
                        updated_any = True

                if updated_any:
                    print("\nEnrollment updated successfully!")
                else:
                    print("\nNo changes were made.")


            elif choice == "4":
                enrollment_id = input("Enter Enrollment ID to delete: ")
                enrollment.delete_enrollment(enrollment_id)

            elif choice == "5":
                print("Exiting Enrollment Menu...")
                enrollment.close()
                break

            else:
                print("Invalid choice! Please try again.")

    except Exception as e:
        print(f"Error: Could not connect to database.\nDetails: {e}")
        sys.exit(1)


if __name__ == "__main__":
    enrollment_menu()
