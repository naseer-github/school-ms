from ..db_config import get_db_connection
from ..models import Admin
import sys

# ----------------------------
# ADMIN MENU INTERFACE
# ----------------------------
def admin_menu():
    try:
        # Try connecting to database
        admin = Admin()
        print("Connected to the database successfully!")

        while True:
            print("\n=== Admin Management Menu ===")
            print("1. Add Admin")
            print("2. View Admins")
            print("3. Update Admin")
            print("4. Delete Admin")
            print("5. Exit")

            choice = input("Enter your choice (1-5): ")

            if choice == "1":
                name = input("Enter name: ")
                city = input("Enter city: ")
                address = input("Enter address: ")
                phone = input("Enter phone: ")
                email = input("Enter email: ")
                username = input("Enter username: ")
                password = input("Enter password: ")
                admin.add_admin(name, city, address, phone, email, username, password)

            elif choice == "2":
                admin.view_admins()

            elif choice == "3":
                admin_id = input("Enter Admin ID to update: ")
                print("Leave field empty if you don’t want to change it.\n")

                # Dictionary of fields and their prompts
                fields = {
                    "admin_name": "New name: ",
                    "admin_city": "New city: ",
                    "admin_address": "New address: ",
                    "admin_phone": "New phone: ",
                    "admin_email": "New email: ",
                    "username": "New username: ",
                    "password": "New password: "
                }

                updated_any = False
                # Loop through each field and update if not empty
                for field, prompt in fields.items():
                    new_value = input(prompt)
                    if new_value.strip():  # only update if user entered something
                        success = admin.update_admin(admin_id, field, new_value)
                        if success:
                            updated_any = True

                if updated_any:
                    print("\nAdmin updated successfully!")
                else:
                    print("\nNo changes were made.")

            elif choice == "4":
                admin_id = input("Enter Admin ID to delete: ")
                admin.delete_admin(admin_id)

            elif choice == "5":
                print("Exiting Admin Menu...")
                admin.close()
                break

            else:
                print("Invalid choice! Please try again.")

    except Exception as e:
        print(f"Error: Could not connect to the database or an unexpected issue occurred.\nDetails: {e}")
        sys.exit(1)


if __name__ == "__main__":
    admin_menu()