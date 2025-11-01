from ..db_config import get_db_connection
from datetime import datetime

class Noticeboard:
    """Model class for managing Noticeboard operations."""

    def __init__(self):
        self.conn = get_db_connection()
        self.cursor = self.conn.cursor()

    def add_notice(self, title, description, posted_by, target_audience='all'):
        """Add a new notice."""
        try:
            query = """
                INSERT INTO noticeboard (title, description, posted_by, target_audience)
                VALUES (%s, %s, %s, %s)
            """
            values = (title, description, posted_by, target_audience)
            self.cursor.execute(query, values)
            self.conn.commit()
            print("\nNotice added successfully!")
        except Exception as e:
            print("Error adding notice:", e)

    def view_notices(self):
        """View all notices."""
        try:
            query = "SELECT notice_id, title, description, posted_by, date_posted, target_audience FROM noticeboard ORDER BY date_posted DESC"
            self.cursor.execute(query)
            notices = self.cursor.fetchall()

            if notices:
                print("\n=== All Notices ===")
                for row in notices:
                    print(f"\nNotice ID: {row[0]}")
                    print(f"Title: {row[1]}")
                    print(f"Description: {row[2]}")
                    print(f"Posted By (Admin ID): {row[3]}")
                    print(f"Date Posted: {row[4]}")
                    print(f"Target Audience: {row[5]}")
                    print("-" * 40)
            else:
                print("\nNo notices found.")

        except Exception as e:
            print("Error viewing notices:", e)

    def update_notice(self, notice_id, field, new_value):
        """Update a specific field of a notice."""
        try:

            valid_fields = ['title', 'description', 'target_audience']
            if field not in valid_fields:
                print("Invalid field! Valid fields are:", valid_fields)
                return
            else:
                query = f"UPDATE noticeboard SET {field} = %s WHERE notice_id = %s"
                self.cursor.execute(query, (new_value, notice_id))
                self.conn.commit()
                if self.cursor.rowcount > 0:
                    return True
                else:
                    return False
        except Exception as e:
            print("Error updating notice:", e)
            return False

    def delete_notice(self, notice_id):
        """Delete a notice by ID."""
        try:
            query = "DELETE FROM noticeboard WHERE notice_id = %s"
            self.cursor.execute(query, (notice_id,))
            self.conn.commit()
            if self.cursor.rowcount > 0:
                print("Notice deleted successfully!")
            else:
                print("Notice ID not found.")
        except Exception as e:
            print("Error deleting notice:", e)

    def close(self):
        """Close database connection."""
        if self.conn.is_connected():
            self.cursor.close()
            self.conn.close()



