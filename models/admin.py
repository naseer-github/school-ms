from .. import get_db_connection
import sys

class Admin:
    def __init__(self):
        """Initialize database connection."""
        try:
            self.conn = get_db_connection()
            self.cursor = self.conn.cursor()
            print("Database connection established (Admin Module).")
        except Exception as e:
            print("Database connection failed:", e)
            raise

    # ----------------------------
    # 1. ADD NEW ADMIN
    # ----------------------------
    def add_admin(self, name, city, address, phone, email, username, password):
        try:
            query = """
            INSERT INTO admin (admin_name, admin_city, admin_address, admin_phone, admin_email, username, password)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            values = (name, city, address, phone, email, username, password)
            self.cursor.execute(query, values)
            self.conn.commit()
            print("Admin added successfully!")
        except Exception as e:
            print("Error adding admin:", e)

    # ----------------------------
    # 2. VIEW ALL ADMINS
    # ----------------------------
    def view_admins(self):
        print("Fetching list of admins...")
        try:
            self.cursor.execute("SELECT admin_id, admin_name, admin_email, admin_city FROM admin")
            rows = self.cursor.fetchall()
            print("\nList of Admins:")
            for row in rows:
                print(f"ID: {row[0]}, Name: {row[1]}, Email: {row[2]}, City: {row[3]}")
        except Exception as e:
            print("Error fetching admins:", e)

    # ----------------------------
    # 3. UPDATE ADMIN INFO
    # ----------------------------
    def update_admin(self, admin_id, field, new_value):
        """Update any admin detail dynamically."""
        try:
            valid_fields = ["admin_name", "admin_city", "admin_address", "admin_phone", "admin_email", "username", "password"]

            if field not in valid_fields:
                print("Invalid field name. Allowed fields are:", ", ".join(valid_fields))
                return False

            query = f"UPDATE admin SET {field} = %s WHERE admin_id = %s"
            self.cursor.execute(query, (new_value, admin_id))
            self.conn.commit()

            if self.cursor.rowcount > 0:
                return True
            else:
                return False
        except Exception as e:
            print("Error updating admin:", e)
            return False

    # ----------------------------
    # 4. DELETE ADMIN
    # ----------------------------
    def delete_admin(self, admin_id):
        try:
            self.cursor.execute("DELETE FROM admin WHERE admin_id = %s", (admin_id,))
            self.conn.commit()

            if self.cursor.rowcount > 0:
                print("Admin deleted successfully.")
            else:
                print("No admin found with that ID.")
        except Exception as e:
            print("Error deleting admin:", e)

    # ----------------------------
    # 5. CLOSE CONNECTION
    # ----------------------------
    def close(self):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
        print("Database connection closed.")
