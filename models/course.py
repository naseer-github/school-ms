from ..db_config import get_db_connection

class Course:
    """Model class for Course table operations."""

    def __init__(self):
        """Initialize database connection."""
        try:
            self.conn = get_db_connection()
            self.cursor = self.conn.cursor()
            print("Database connection established (Course Module).")
        except Exception as e:
            print("Database connection failed:", e)
            raise

    def add_course(self, name, code, description, teacher_id, credit_hours):
        """Insert a new course record."""
        try:
            query = """
                INSERT INTO course
                (course_name, course_code, course_description, teacher_id, credit_hours)
                VALUES (%s, %s, %s, %s, %s)
            """
            values = (name, code, description, teacher_id if teacher_id else None, credit_hours)
            self.cursor.execute(query, values)
            self.conn.commit()
            print("Course added successfully!")
        except Exception as e:
            print("Error adding course:", e)

    def view_courses(self):
        """Fetch and display all course records."""
        try:
            query = """
                SELECT c.course_id, c.course_name, c.course_code, c.course_description, 
                       t.teacher_name AS assigned_teacher, c.credit_hours
                FROM course c
                LEFT JOIN teacher t ON c.teacher_id = t.teacher_id
            """
            self.cursor.execute(query)
            rows = self.cursor.fetchall()
            if rows:
                print("\n--- Course Records ---")
                for row in rows:
                    print(row)
            else:
                print("No course records found.")
        except Exception as e:
            print("Error viewing courses:", e)

    def update_course(self, course_id, field, new_value):
        """Update a specific field for a course."""
        try:
            query = f"UPDATE course SET {field} = %s WHERE course_id = %s"
            self.cursor.execute(query, (new_value, course_id))
            self.conn.commit()
            return True
        except Exception as e:
            print("Error updating course:", e)
            return False

    def delete_course(self, course_id):
        """Delete a course by ID."""
        try:
            self.cursor.execute("DELETE FROM course WHERE course_id = %s", (course_id,))
            self.conn.commit()
            print("Course deleted successfully!")
        except Exception as e:
            print("Error deleting course:", e)

    def close(self):
        """Close the database connection."""
        if self.conn.is_connected():
            self.cursor.close()
            self.conn.close()

