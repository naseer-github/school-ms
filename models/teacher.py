from ..db_config import get_db_connection

class Teacher:
    """Model class for Teacher table operations."""

    def __init__(self):
        """Initialize database connection."""
        try:
            self.conn = get_db_connection()
            self.cursor = self.conn.cursor()
            print("Database connection established (Teacher Module).")
        except Exception as e:
            print("Database connection failed:", e)
            raise

    def add_teacher(self, name, city, address, phone, email, qualification, joining_date, username, password):
        try:
            query = """
                INSERT INTO teacher
                (teacher_name, teacher_city, teacher_address, teacher_phone, teacher_email, qualification, joining_date, username, password)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            values = (name, city, address, phone, email, qualification, joining_date, username, password)
            self.cursor.execute(query, values)
            self.conn.commit()
            print("Teacher added successfully!")
        except Exception as e:
            print("Error adding teacher:", e)

    def view_teachers(self):
        try:
            self.cursor.execute("SELECT * FROM teacher")
            rows = self.cursor.fetchall()
            if rows:
                print("\n--- Teacher Records ---")
                for row in rows:
                    print(f"ID: {row[0]}, Name: {row[1]}, City: {row[2]}, Address: {row[3]}, Phone: {row[4]}, Email: {row[5]}, Qualification: {row[6]}, Joining Date: {row[7]}")
            else:
                print("No teacher records found.")
        except Exception as e:
            print("Error viewing teachers:", e)

    def update_teacher(self, teacher_id, field, new_value):
        try:
            query = f"UPDATE teacher SET {field} = %s WHERE teacher_id = %s"
            self.cursor.execute(query, (new_value, teacher_id))
            self.conn.commit()
            return True
        except Exception as e:
            print("Error updating teacher:", e)
            return False

    def delete_teacher(self, teacher_id):
        try:
            self.cursor.execute("DELETE FROM teacher WHERE teacher_id = %s", (teacher_id,))
            self.conn.commit()
            print("Teacher deleted successfully!")
        except Exception as e:
            print("Error deleting teacher:", e)

    def close(self):
        if self.conn.is_connected():
            self.cursor.close()
            self.conn.close()
