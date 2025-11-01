from ..db_config import get_db_connection

class Worker:
    """Model class for Worker table operations."""

    def __init__(self):
        """Initialize database connection."""
        try:
            self.conn = get_db_connection()
            self.cursor = self.conn.cursor()
            print("Database connection established (Worker Module).")
        except Exception as e:
            print("Database connection failed:", e)
            raise

    def add_worker(self, name, city, address, phone, email, duty_description, shift_time, username, password):
        """Insert a new worker record."""
        try:
            query = """
                INSERT INTO worker
                (worker_name, worker_city, worker_address, worker_phone, worker_email, 
                 duty_description, shift_time, username, password)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            values = (name, city, address, phone, email, duty_description, shift_time, username, password)
            self.cursor.execute(query, values)
            self.conn.commit()
            print("Worker added successfully!")
        except Exception as e:
            print("Error adding worker:", e)

    def view_workers(self):
        """Fetch and display all worker records."""
        try:
            self.cursor.execute("SELECT * FROM worker")
            rows = self.cursor.fetchall()
            if rows:
                print("\n--- Worker Records ---")
                for row in rows:
                    print(row)
            else:
                print("No worker records found.")
        except Exception as e:
            print("Error viewing workers:", e)

    def update_worker(self, worker_id, field, new_value):
        """Update a specific field for a worker."""
        try:
            query = f"UPDATE worker SET {field} = %s WHERE worker_id = %s"
            self.cursor.execute(query, (new_value, worker_id))
            self.conn.commit()
            return True
        except Exception as e:
            print("Error updating worker:", e)
            return False

    def delete_worker(self, worker_id):
        """Delete a worker by ID."""
        try:
            self.cursor.execute("DELETE FROM worker WHERE worker_id = %s", (worker_id,))
            self.conn.commit()
            print("Worker deleted successfully!")
        except Exception as e:
            print("Error deleting worker:", e)

    def close(self):
        """Close the database connection."""
        if self.conn.is_connected():
            self.cursor.close()
            self.conn.close()
