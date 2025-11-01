from ..db_config import get_db_connection

class Enrollment:
    """Model class for Enrollment table operations."""

    def __init__(self):
        """Initialize database connection."""
        try:
            self.conn = get_db_connection()
            self.cursor = self.conn.cursor()
            print("Database connection established (Enrollment Module).")
        except Exception as e:
            print("Database connection failed:", e)
            raise

    def add_enrollment(self, student_id, course_id, marks_obtained, attendance_percentage):
        """Insert a new enrollment record."""
        try:
            # Validate foreign keys
            self.cursor.execute("SELECT student_id FROM student WHERE student_id = %s", (student_id,))
            student_exists = self.cursor.fetchone()

            self.cursor.execute("SELECT course_id FROM course WHERE course_id = %s", (course_id,))
            course_exists = self.cursor.fetchone()

            if not student_exists:
                print(f"Error: Student ID {student_id} does not exist.")
                return
            if not course_exists:
                print(f"Error: Course ID {course_id} does not exist.")
                return

            query = """
                INSERT INTO enrollment (student_id, course_id, marks_obtained, attendance_percentage)
                VALUES (%s, %s, %s, %s)
            """
            values = (student_id, course_id, marks_obtained, attendance_percentage)
            self.cursor.execute(query, values)
            self.conn.commit()
            print("Enrollment added successfully!")

        except Exception as e:
            print("Error adding enrollment:", e)

    def view_enrollments(self):
        """Fetch and display all enrollments with student and course details."""
        try:
            query = """
                SELECT e.enrollment_id, 
                       s.student_name, 
                       c.course_name, 
                       e.marks_obtained, 
                       e.attendance_percentage
                FROM enrollment e
                JOIN student s ON e.student_id = s.student_id
                JOIN course c ON e.course_id = c.course_id
                ORDER BY e.enrollment_id
            """
            self.cursor.execute(query)
            rows = self.cursor.fetchall()

            if rows:
                print("\n--- Enrollment Records ---")
                for row in rows:
                    print(f"ID: {row[0]} | Student: {row[1]} | Course: {row[2]} | Marks: {row[3]} | Attendance: {row[4]}%")
            else:
                print("No enrollment records found.")
        except Exception as e:
            print("Error viewing enrollments:", e)

        def update_enrollment(self, enrollment_id, field, new_value):
            """Update a specific field in an enrollment record with validation."""
            try:
                #1. Only allow updates to valid fields
                valid_fields = ["student_id", "course_id", "marks_obtained", "attendance_percentage"]
                if field not in valid_fields:
                    print(f"Error: '{field}' is not a valid field to update.")
                    return False

                #2. Validate foreign keys if needed
                if field == "student_id":
                    self.cursor.execute("SELECT student_id FROM student WHERE student_id = %s", (new_value,))
                    if not self.cursor.fetchone():
                        print(f"Error: Student ID {new_value} does not exist in the student table.")
                        return False

                if field == "course_id":
                    self.cursor.execute("SELECT course_id FROM course WHERE course_id = %s", (new_value,))
                    if not self.cursor.fetchone():
                        print(f"Error: Course ID {new_value} does not exist in the course table.")
                        return False

                #3. Perform the update
                query = f"UPDATE enrollment SET {field} = %s WHERE enrollment_id = %s"
                self.cursor.execute(query, (new_value, enrollment_id))
                self.conn.commit()

                print(f"{field} updated successfully!")
                return True

            except Exception as e:
                print("Error updating enrollment:", e)
                return False


    def delete_enrollment(self, enrollment_id):
        """Delete an enrollment record."""
        try:
            self.cursor.execute("DELETE FROM enrollment WHERE enrollment_id = %s", (enrollment_id,))
            self.conn.commit()
            print("Enrollment deleted successfully!")
        except Exception as e:
            print("Error deleting enrollment:", e)

    def close(self):
        """Close the database connection."""
        if self.conn.is_connected():
            self.cursor.close()
            self.conn.close()
