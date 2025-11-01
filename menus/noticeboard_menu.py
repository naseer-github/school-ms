from ..models import Noticeboard

def noticeboard_menu():
    nb = Noticeboard()
    try:
        while True:
            print("\n=== Noticeboard Menu ===")
            print("1. Add Notice")
            print("2. View Notices")
            print("3. Update Notice")
            print("4. Delete Notice")
            print("5. Exit")

            choice = input("Enter your choice (1-5): ")

            if choice == "1":
                title = input("Enter notice title: ")
                description = input("Enter description: ")
                posted_by = input("Enter Admin ID who is posting: ")
                target = input("Target audience (students/teachers/workers/all): ") or "all"
                nb.add_notice(title, description, posted_by, target)

            elif choice == "2":
                nb.view_notices()

            elif choice == "3":
                nid = input("Enter Notice ID to update: ")
                print("Leave field empty if you don’t want to change it.\n")

                fields = {
                    "title": "New title: ",
                    "description": "New description: ",
                    "target_audience": "New target audience: "
                }

                updated_any = False
                for field, prompt in fields.items():
                    new_value = input(prompt)
                    if new_value.strip():
                        success = nb.update_notice(nid, field, new_value)
                        if success:
                            updated_any = True
                if updated_any:
                    print("\nNotice updated successfully!")
                else:
                    print("\nNo changes were made.")
                        
            elif choice == "4":
                nid = input("Enter Notice ID to delete: ")
                nb.delete_notice(nid)

            elif choice == "5":
                nb.close()
                print("Exiting Noticeboard menu...")
                break

            else:
                print("Invalid choice! Try again.")

    except Exception as e:
        print("Error:", e)
        nb.close()

if __name__ == "__main__":
    noticeboard_menu()
