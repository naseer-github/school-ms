from ..db_config import get_db_connection

class Student:
    """Model class for Student table operations."""

    def __init__(self):
        """Initialize database connection."""
        try:
            self.conn = get_db_connection()
            self.cursor = self.conn.cursor()
            print("Database connection established (Student Module).")
        except Exception as e:
            print("Database connection failed:", e)
            raise

    def add_student(self, name, city, address, phone, email, date_of_birth, enrollment_date, username, password):
        """Insert a new student record."""
        try:
            query = """
                INSERT INTO student
                (student_name, student_city, student_address, student_phone, student_email, 
                 date_of_birth, enrollment_date, username, password)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            values = (name, city, address, phone, email, date_of_birth, enrollment_date, username, password)
            self.cursor.execute(query, values)
            self.conn.commit()
            print("Student added successfully!")
        except Exception as e:
            print("Error adding student:", e)

    def view_students(self):
        """Fetch and display all student records."""
        try:
            self.cursor.execute("SELECT * FROM student")
            rows = self.cursor.fetchall()
            if rows:
                print("\n--- Student Records ---")
                for row in rows:
                    print(row)
            else:
                print("No student records found.")
        except Exception as e:
            print("Error viewing students:", e)

    def update_student(self, student_id, field, new_value):
        """Update a specific field for a student."""
        try:
            query = f"UPDATE student SET {field} = %s WHERE student_id = %s"
            self.cursor.execute(query, (new_value, student_id))
            self.conn.commit()
            return True
        except Exception as e:
            print("Error updating student:", e)
            return False

    def delete_student(self, student_id):
        """Delete a student by ID."""
        try:
            self.cursor.execute("DELETE FROM student WHERE student_id = %s", (student_id,))
            self.conn.commit()
            print("Student deleted successfully!")
        except Exception as e:
            print("Error deleting student:", e)

    def close(self):
        """Close the database connection."""
        if self.conn.is_connected():
            self.cursor.close()
            self.conn.close()
