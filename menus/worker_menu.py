from ..models import Worker
import sys

def worker_menu():
    """Menu for managing worker records."""
    try:
        worker = Worker()
        print("Connected to the database successfully!")

        while True:
            print("\n=== Worker Management Menu ===")
            print("1. Add Worker")
            print("2. View Workers")
            print("3. Update Worker")
            print("4. Delete Worker")
            print("5. Exit")

            choice = input("Enter your choice (1-5): ")

            if choice == "1":
                name = input("Enter worker name: ")
                city = input("Enter worker city: ")
                address = input("Enter worker address: ")
                phone = input("Enter worker phone: ")
                email = input("Enter worker email: ")
                duty = input("Enter duty description: ")
                shift = input("Enter shift time: ")
                username = input("Enter username: ")
                password = input("Enter password: ")

                worker.add_worker(name, city, address, phone, email, duty, shift, username, password)

            elif choice == "2":
                worker.view_workers()

            elif choice == "3":
                worker_id = input("Enter Worker ID to update: ")
                print("Leave field empty if you don’t want to change it.\n")

                fields = {
                    "worker_name": "New name: ",
                    "worker_city": "New city: ",
                    "worker_address": "New address: ",
                    "worker_phone": "New phone: ",
                    "worker_email": "New email: ",
                    "duty_description": "New duty description: ",
                    "shift_time": "New shift time: ",
                    "username": "New username: ",
                    "password": "New password: "
                }

                updated_any = False
                for field, prompt in fields.items():
                    new_value = input(prompt)
                    if new_value.strip():
                        success = worker.update_worker(worker_id, field, new_value)
                        if success:
                            updated_any = True

                if updated_any:
                    print("\nWorker updated successfully!")
                else:
                    print("\nNo changes were made.")

            elif choice == "4":
                worker_id = input("Enter Worker ID to delete: ")
                worker.delete_worker(worker_id)

            elif choice == "5":
                print("Exiting Worker Menu...")
                worker.close()
                break

            else:
                print("Invalid choice! Please try again.")

    except Exception as e:
        print(f"Error: Could not connect to database.\nDetails: {e}")
        sys.exit(1)


if __name__ == "__main__":
    worker_menu()
