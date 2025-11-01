import sys
from .menus import (
    admin_menu,
    teacher_menu,
    student_menu,
    worker_menu,
    course_menu,
    enrollment_menu,
    noticeboard_menu
)
from .db_config import get_db_connection


def main_menu():
    print("\n============================")
    print("  SCHOOL MANAGEMENT SYSTEM  ")
    print("============================")
    print("1. Admin Management")
    print("2. Teacher Management")
    print("3. Student Management")
    print("4. Worker Management")
    print("5. Course Management")
    print("6. Enrollment Management")
    print("7. Noticeboard")
    print("0. Exit")
    print("============================")


def main():
    try:
        # Check database connection
        conn = get_db_connection()
        print("Database connection successful.")
        conn.close()
    except Exception as e:
        print(f"Database connection failed: {e}")
        sys.exit()

    while True:
        main_menu()
        choice = input("Enter your choice (0-7): ").strip()

        if choice == '1':
            admin_menu()
        elif choice == '2':
            teacher_menu()
        elif choice == '3':
            student_menu()
        elif choice == '4':
            worker_menu()
        elif choice == '5':
            course_menu()
        elif choice == '6':
            enrollment_menu()
        elif choice == '7':
            noticeboard_menu()
        elif choice == '0':
            print("\nExiting the system... Goodbye!")
            break
        else:
            #invalid choice
            print("⚠️ Invalid choice! Please try again.")
print("hello from main.py")
print("hello from practice_branch")

if __name__ == "__main__":
    main()
